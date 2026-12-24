# 用同一个切口的全方向反射去掉一次对数

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。对[二进区间](interval.md#结论)改用[远处三腿的 Hilbert–Schmidt 界](../arrival/hilbert.md)。先在过去的窗口空间正交化。未来一侧必须使用横向零动量的准确差分，球壳替换的误差只在每一行首尾各付一次。

## 结论

沿用[二进区间](interval.md#两个输入)的 $w_j,\mu_j,V$。记
$$
     X_j=w_{j+1}-w_j,\qquad
     S_p(f,h)=V(p,f)V(p,h)-\tfrac12
                         \langle z_p^2\bar z_f\bar z_h\rangle .
$$
$p$ 是支于 $Q_{2^a/1000}$ 的任意格点概率。$[a,b)$ 是充分晚的二进指标段，$n=b-a\ge1$，$m=\sum_{j=a}^{b-1}\mu_j$。对每个固定 $M>0$，
$$
   \boxed{\qquad
      S_p(w_b-w_a,w_b-w_a)+V(p,w_b-w_a)^2
             \lesssim_M \log(2+n)\,[m+(1+n)^{-M}] .
          \qquad}                                                   \tag{1}
$$
无需 W、二荷纪录或普通磁振幅下界。可将最后的右侧换成 $C m\log(2+n+1/m)$，在 $m=0$ 时取零。

## 上三角矩阵的估计

设 $T$ 为 $n$ 阶严格上三角实矩阵。若对每一个切口 $k$ 有
$$
                   \sum_{i\le k<j}|T_{ij}|^2\le B^2 ,
$$
则
$$
                    \|T\|_{2\to2}\lesssim B\sqrt{\log(2+n)} .       \tag{2}
$$
确实，取实单位列 $u,v$，记 $c_{ij}=\sum_{k=i}^{j-1}(u_k^2+v_{k+1}^2)$。则 $\sum_{i<j}|T_{ij}|^2 c_{ij}\le2B^2$。另一方面固定 $j$，按 $i$ 从大至小累加，以积分上界得
$$
     \sum_{i<j} \frac{u_i^2 v_j^2}{c_{ij}}
         \le v_j^2\log(1+1/v_j^2).
$$
分子为零的项按零读。对 $j$ 求和由凹性至多 $\log(1+n)$，故对 $\sum u_i T_{ij}v_j$ 用 Cauchy 得 (2)。

## 两份平方和

用形式基 $\xi_i$ 代表 $X_i$，赋内积
$$
         (\xi_i,\xi_j)=S_p(X_i,X_j)+\epsilon\mathbf1_{i=j},
                      \qquad 0<\epsilon\le1 .
$$
依指标先后作 Gram–Schmidt 得规范正交基 $e_i$，$i=a,\ldots,b-1$。记 $d_i$ 是以 $e_i$ 在 $\xi$ 中的系数作相同组合所得的实窗。令
$$
      Y_i=\tfrac12 z_p^2\bar z_{d_i}-V(p,d_i)z_p,\qquad
          -\langle Y_i\bar z_h\rangle=S_p(d_i,h).
$$
若 $i<j$，则 $(e_i,\xi_j)=S_p(d_i,X_j)$，因为两个形式系数表的支撑不交。

选正整数
$$
               g=\left\lceil C_0\log_2(2+n+1/\epsilon)\right\rceil
$$
其中 $C_0$ 充分大且固定。对每个 $a\le k<b$，在距原点 $D_k=2^{k+g-4}$ 的六张坐标整面上置
$$
              B_{ik}^2=D_k\max_\Theta
                         \langle Y_i\Theta Y_i\rangle,\qquad i\le k .
$$
则
$$
                           \sum_{i\le k} B_{ik}^2\lesssim1 .          \tag{3}
$$
确实，只在 $a,\ldots,k$ 这些原始 $X_l$ 上用[全方向反射 (1)](../arrival/hilbert.md#结论)。各窗支在 $Q_{8\cdot 2^k}$，各自一次范数 $O(2^k)$，$V(p,|X_l|)\lesssim1$。正交化只用这个前段，故取迹给六张面上各自的平方和。$g$ 的选择吸收 $n^2\epsilon^{-1}(8\cdot2^k/D_k)^\alpha$。这里绝对权的假设只对单步原始窗使用。

取 $Y_i$ 关于第一轴坐标取反的偶部 $Y_i^+$。记[通量正矩阵](../reconnect/prefix.md#利用通量的正矩阵)中
$$
      P_i(j)=\mathcal F_{Y_i^+,z_0}(2^j),\quad
      L_i(j)=\mathcal F_{Y_i^+,Y_i^+}(2^j),\quad
      F_j=\mathcal F_{z_0,z_0}(2^j).
$$
$i\le k,\ j\ge k+g$ 时，[反射传播](../../continuity/prediction.md#结论)及[球壳通量比较](../reconnect/flux.md#证明)给
$$
 \begin{aligned}
       0\le L_i(j)&\lesssim B_{ik}^2,\\
       |\langle Y_i\bar z_{w_j}\rangle-P_i(j)|
                              &\lesssim B_{ik} E_{2^j},\\
      |P_i(j+1)-P_i(j)|^2
            &\le [L_i(j)-L_i(j+1)](F_j-F_{j+1}).
 \end{aligned}                                                       \tag{4}
$$
前两式只用六向反射范数在所有 $D\ge D_k$ 至多 $C B_{ik}/\sqrt D$。偶化不增加六向最大值，径向壳在该反射下不变。末式来自两个半正定矩阵之差仍半正定。因而在每一个固定的早晚分隔处，不但早侧行可以求和，晚侧列也可以望远镜求和，
$$
       \sum_{\substack{i\le k\\j\ge k+g}}
               \frac{|P_i(j+1)-P_i(j)|^2}{\mu_j}
                    \le\sum_{i\le k} L_i(k+g)\lesssim1 .             \tag{5}
$$
这里及下文指标限于 $[a,b)$，分母零的项按零读。此步用 $\mu_j\ge F_j-F_{j+1}$。

## 每行只换首尾

把 $\sum_j(e_i,\xi_j)$ 分成 $i\le j<i+2g$ 及 $j\ge i+2g$ 两部分，$j<i$ 时为零。前者在 $i$ 上的平方和至多
$$
     2g\sum_j\sum_i|(e_i,\xi_j)|^2
              \lesssim g (m+n\epsilon)
$$
由[单步界](interval.md#两个输入)。后者非空时恰为
$\langle Y_i\bar z_{w_{i+2g}}\rangle-\langle Y_i\bar z_{w_b}\rangle$。以 (4) 将两项各换成 $P_i$，所有行的替换误差平方和至多 $C m$。确实首端分别以 $k=i$ 用 $B_{ii}\lesssim1$，$\sum_{i+2g<b} E_{2^{i+2g}}^2\le m$。末端共同取 $k=b-2g$ 用 (3)，且 $E_{2^b}^2\le\mu_{b-1}$。没有非空行时不做替换。

仅余矩阵
$$
        T_{ij}=\mathbf1_{\{j\ge i+2g\}}
                  \frac{P_i(j)-P_i(j+1)}{\sqrt{\mu_j}}
$$
作用于列 $(\sqrt{\mu_j})_j$。对切口 $l$，$i\le l<j$ 中有贡献者必满足 $i\le l-g$ 或 $j\ge l+g$。分别在 $k=l-g$ 和 $k=l$ 用 (5)，越过左端的空项省去。因此 (2) 给输出平方和 $O(m\log(2+n))$。合并得到
$$
   S_p(w_b-w_a,w_b-w_a)+n\epsilon
      =\sum_i\left|\sum_j(e_i,\xi_j)\right|^2
                         \lesssim g(m+n\epsilon).
$$
余下的普通二点平方直接由[单臂通量 (2)](../reconnect/flux.md#结论)至多 $C m$。取 $\epsilon=(1+n)^{-1-M}$ 即得 (1)，取 $\epsilon=\min(1,m/n)$ 即得另一版本，$m=0$ 用单步界。

## 对二荷的推论

再设 $N\ge3$ 且 $\limsup_R Rg_R>0$。记 $g_R=\langle z_0\bar z_{Re_1}\rangle$，$b_R=\langle z_0^2\bar z_{Re_1}^2\rangle^{1/2}$，$u_j=b_{2^j}/(\sqrt2 g_{2^j})$。有
$$
       \boxed{\qquad
        R b_R\longrightarrow0,\qquad
          -\log(R b_R)=o(\log\log R),\qquad
         \sum_{j\ge3}\frac{\log_+(1/u_j)}{j\log^2 j}<\infty .
          \qquad}                                                   \tag{6}
$$
取任意一列不交的半开段 $[a_i,b_i)$，其上 $u_{b_i}\le u_{a_i}/2$。由[两端二荷比的读出 (3)](loss.md#在一段上读出二荷比)，所有充分晚的这种段在 (1) 左侧均有固定正下界，只需取支在内球的光滑格点概率。又 $u_{j+1}/u_j\to1$，故段长趋无穷。取 $M=2$，得
$$
                      \sum_i \frac{1}{\log(2+b_i-a_i)}<\infty .
$$
如[逐次折半](loss.md#对所有折半相加)，在首次降至左端一半时开下一段，每次下降因子不超过三。在 $J$ 以前完成的段数为 $o(\log J)$，每一完成段对 (6) 中级数的贡献至多 $C/\log(2+b_i)$。用 $Rg_R\to A>0$ 和 $b_R$ 沿轴不增填入中间半径。趋零来自[无条件的二荷界](charge.md)。

特别，写 $h_R(i)=R^{-2}f(i/R)$，$f$ 为非负固定光滑紧支形状，$a_4(R)=\langle z_0^4\bar z_{h_R}^4\rangle/24$。则不可能在一组有正上密度的二进指标 $j$ 上有
$$
                     a_4(2^j)\ \gtrsim\ u_j^K
$$
对任意一个固定 $K>0$ 成立。确实取宽体积窗 $F_R$，在原点附近一只正比例盒 $B$ 内每个 $i$ 都有 $F_R\ge R^{-1/2}\tau_i h_R$，同时满足[四荷接触 (1)](third.md#用张量三荷之和支付中心时间的方差)中的高度和支撑条件。正展开给 $A/R\gtrsim a_4(R)$，故 $\sum_j a_4(2^j)^2/\sqrt j<\infty$，而 (6) 蕴含 $u_j^K\ge j^{-1/5}$ 于充分大 $j$。在正上密度集上这会使级数发散。此处尚缺的是由普通磁振幅不消失推出这样的四荷下界，或得到独立的矛盾。
