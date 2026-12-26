# 齐次改权模型在弱电荷下的余项

研究推导，待复核。本页不采用[稀疏细格标记](mark.md)。只在 [GG 已到末层的公式](terminal.md)插入有界函数，控制余项与原 GG 的误差小于物理电荷的任意固定次幂。关键是二阶差作为二次型非负，从而**每个方向只须一个粗面**。其余测试由平移和频域逼近处理，无需把同一粗网格上的面平均宣称为稠密。

## 量词和结论

取[末层标记的参数](terminal.md#末层标记与抽象气体)。固定 $\kappa,d$，取充分大的 $\ell$，$E_0=e^{-\ell}$、$e=E_0/\sqrt d$、$c_e=e/(2\pi)$、$a=d5^{-N}$、$c=a c_e^2$。在与所选 GG 同一反项及环面上，每个对偶边统一使用[高斯卷积权](convolution.md)，$\beta_N\in[\beta_0,\beta_\chi]$，$\beta_0>0$。每个 $N$ 先送 $M\to\infty$，再取 $N\to\infty$ 的任意共同聚点。

在该聚点上记归一余项为 $Y_*(H)/c_e$，归一原模型为 $J_{\rm G}(H)/c_e$，分别写作 $Y'(H),G'(H)$。这里 $Y=X-I$，[格距读法](separation.md#实际磁通的连续读数)为 $\langle A_a(H),Y\rangle$。两者均有单位 $L^2$ 高斯矩母函数上界。对任意固定实 Schwartz 向量场 $H$，存在 $b>0$ 使
$$
  \boxed{\begin{aligned}
   0&\le E Y'(H)^2-E G'(H)^2\le C_H e^{-b/E_0^2},\\
   0&\le E e^{iG'(H)}-E e^{iY'(H)}\le C_H e^{-b/E_0^2}.
  \end{aligned}}                                                    \tag{1}
$$
同一误差类型适用于所有固定阶混合矩和累积量，取绝对值且 $b$ 可随阶改变。常数一致于所选聚点和充分大的 $\ell$。这里先取两个极限，最后才考察 $\ell\to\infty$，结论在固定 $e$ 仍有余量。

## 给两个商边缘加同一份纵向高斯

沿用[熵密度比较 (2)](residual.md#低相对熵的两个边缘)。$\pi_0,\pi$ 分别是原 GG 和卷积的整数梯度商律，$P$ 为投影到 $\ker\partial$，$P^\perp=1-P$。有
$$
                 D(\pi\Vert\pi_0)\le C u (5^N M)^3,
                  \qquad u=e^{-1/(24c)}.
$$
对一般对偶边表 $B$，取
$$
           Q_B(k)=e^{-c\|B\|^2/2+2\pi c\langle B,Pk\rangle}.
$$
写 $\chi_{\rm G},\chi_Y$ 为两种真空的实际 GG 磁通及卷积余项特征函数。因 $Q_B=e^{-c\|P^\perp B\|^2/2}Q_{PB}$，由[横向源公式](separation.md#横向源)，
$$
 \begin{aligned}
  E_{\pi_0} Q_B&=e^{-c\|P^\perp B\|^2/2}\chi_{\rm G}(B),\\
  E_\pi Q_B&=e^{-c\|P^\perp B\|^2/2}\chi_Y(PB),\qquad
  E_\pi Q_B^2\le e^{c\|B\|^2}.
 \end{aligned}                                                      \tag{2}
$$
第一行用到原 GG 的精确闭性。最后一步用 $Q_B^2=e^{c\|B\|^2}Q_{2B}$。令 $Z$ 为独立高斯边表，协方差 $cP^\perp$。若 $B_i$ 两两支撑不交，则
$$
       E_{\pi_0}\prod_i Q_{B_i}
          = E_{\rm G,Z}\exp\left(i\sum_i
                        \langle B_i,X^{\rm G}+Z\rangle\right).         \tag{3}
$$
它对每一项另乘任意实频率后仍成立。引入这个高斯是为了对**未投影**的粗面窗使用不交性。

## 将浓度转成单窗的比较

固定一个方向，取间隔十个粗格步以上的 $n\ge c_0 M^3$ 个同向面。用 $B_i$ 表示将 $X^{\rm G}$ 读成[真粗面 $T_i$](terminal.md#真曲率的同时越窗概率)的边表，故 $\langle B_i,X^{\rm G}\rangle=T_i$ 且 $c\|B_i\|^2\le 1$。由 $X^{\rm G}=\sqrt c\,*\mathfrak f$，这个上界也可从面平均一步平方范数至多五直接得到。各表为不交平移。取 $|s|\le1$，
$$
        q_i=Q_{s B_i},\qquad P_i=1-tq_i+t^2 q_i^2,\qquad 0<t<t_0'.
$$
设 $K_i=c s^2\|B_i\|^2\le1$。由 (3)，写 $\xi_i=\langle B_i,Z\rangle$，
$$
 E_{\pi_0}\prod_iP_i
    =E_{\rm G,Z}\prod_i
       (1-t e^{is(T_i+\xi_i)}+t^2 e^{K_i}e^{2is(T_i+\xi_i)}).
$$
左边正，右边先取模，每项至多 $\exp(-t\cos(s(T_i+\xi_i))+C t^2)$。给定全部 $T_i$，$\xi$ 的协方差算子范数至多一，由 $c\|B_i\|^2\le1$ 及支撑不交。余弦总和关于 $\xi$ 的 Lipschitz 常数至多 $\sqrt n$，故按[高斯插值指数矩](../gauge/coarse.md#加入任意固定的局部测试)，积去 $Z$ 时可付 $C n t^2$，把每项余弦改为 $f_i(T_i)=e^{-s^2 E\xi_i^2/2}\cos(s T_i)$。代入[末层浓度 (4)](terminal.md#真曲率的同时越窗概率) 得
$$
     \log E_{\pi_0}\prod_iP_i
          \le -t\sum_i E_{\pi_0}q_i
                              +C n(t^2+t\epsilon_\ell),
        \qquad \epsilon_\ell=C e^{-b_0/E_0^2}.                       \tag{4}
$$
这里 $E_{\rm G}f_i(T_i)=E_{\pi_0}q_i$，$t_0'$ 可选成与 $\ell$ 无关的正常数。

另一方面对 $y\ge0$ 有 $\log(1-y+y^2)\ge-y-Cy^2$。用 (2) 及相对熵变分不等式，
$$
       -t\sum_i E_\pi q_i-C n t^2
                \le E_\pi\sum_i\log P_i
                \le D(\pi\Vert\pi_0)+\log E_{\pi_0}\prod_iP_i .
$$
两律均平移不变。用 (4) 代入，取 $B=B_1$，再用 (2) 即得
$$
  0\le\chi_{\rm G}(s B)-\chi_Y(sPB)
             \le C(t+\epsilon_\ell+u5^{3N}/t).                      \tag{5}
$$
不等式左端来自[带荷扇区比较 (3)](pressure.md#固定有限环面的估计)，因为 $\chi_{\rm G}(sPB)=\chi_{\rm G}(sB)$。右端只用一个符号，若没有扇区比较也可将 $t$ 换号估计另一侧。

## 二阶差和连续帐篷窗

对每个格距，$D_N=E_W YY^{\mathsf T}-E_{\rm G} X^{\rm G}(X^{\rm G})^{\mathsf T}$ 是半正定矩阵，由[双副本推论 (2)](pressure.md#固定有限环面的估计)。固定 $\ell$，在 (5) 先取热力学极限，再送 $N\to\infty$、$t\downarrow0$。两侧第四矩有统一界，故
$$
             \limsup_N\limsup_M (PB)^{\mathsf T}D_N(PB)
                  \le C(\epsilon_\ell/s^2+s^2)
                            \le C'\sqrt{\epsilon_\ell}               \tag{6}
$$
最后取 $s=\epsilon_\ell^{1/4}$。由于原 GG 读数对梯度恰为零，$PB$ 可换回 $B$。这里还须证明余项对所丢梯度渐近为零，具体如下。

对每个细边基表按[截断分解 (5)](separation.md#一般源和截断)取半径 $R=\lceil e^{\eta/c}\rceil$，再按 $B$ 线性相加。得 $P^\perp B=Dv_R+P^\perp E_R$，$\|E_R\|_2\lesssim R^{-1/2}\|B\|_1$，$\|Dv_R\|_1\lesssim R^3\|B\|_1$。先送足够大环面，所以截断没有绕接。$\|B\|_1$ 在固定 $\ell$ 时只随 $5^N$ 多项式增长。$E_R$ 项用高斯矩界。对 $Dv_R$，由 $\partial Y=-\partial I$、[整数二阶比较 (2)](convolution.md#定义和结论) 及普通流闭性，
$$
     \limsup_{M\to\infty} E_W\langle Dv_R,Y\rangle^2
                  \le C e^{-1/(792c)}\|Dv_R\|_1^2 .
$$
取 $0<6\eta<1/792$，两项均趋零。

取法向 $i$，写 $\tau(s)=(1-|s-1|)_+$，
$$
       h_i(x)=d^{-3/2} e_i\mathbf1_{[0,d)}(x_i)
                                \prod_{j\ne i}\tau(x_j/d).
$$
按[粗面到测试窗的换算](../gauge/family.md#共同结论)，$B$ 对应 $h_i/c_e$，即 $\sqrt c B$ 的细格单元常值嵌入趋向 $h_i$。两份高斯界都允许作这个 $L^2$ 逼近。写 $D_*$ 为两种归一极限的二阶矩差，故
$$
        0\preceq D_*\preceq 1,\qquad
                  D_*(h_i,h_i)\le C\sqrt{\epsilon_\ell}.            \tag{7}
$$
同格距两律均在全部细格平移下不变，连续极限因 $L^2$ 平移连续性而全平移不变，不必改变所选反项。

## 从三个方向到任意测试

因全平移不变，$D_*$ 在 Fourier 空间为矩阵乘子 $M(p)$，$0\preceq M\preceq1$ 几乎处处。确实，该有界算子和全部平移对易，因而和它们的联合谱投影对易，逐分量即乘法算子。$h_i$ 的非零分量 Fourier 变换取模后是常数乘
$$
        d^{3/2}|\operatorname{sinc}(dp_i/2)|
                         \prod_{j\ne i}\operatorname{sinc}^2(dp_j/2).
$$
去掉距任一 $p_j\in(2\pi/d)\mathbb Z$ 不超过 $\rho$ 的带，$0<\rho<1$。在余下区域该模长至少 $C_d\rho^5(1+|p|)^{-5}$。对固定 Schwartz 场 $H$，带内 $\int|\hat H|^2\le C_H\rho$，沿每条平行带用快速衰减再求和。带外用矩阵正性将二次型压到 $3\sum_i M_{ii}|\hat H_i|^2$。故 (7) 得
$$
   0\le D_*(H,H)\le C_H
                     \big(\rho+\rho^{-10}\sqrt{\epsilon_\ell}\big).
$$
取 $\rho=\epsilon_\ell^{1/22}$。实源特征函数的差再用[压强页 (3) 的证明](pressure.md#固定有限环面的估计)中**未把二次型换成迹之前**的界，
$$
     0\le E e^{iG'(H)}-E e^{iY'(H)}
           \le e^{\|H\|_2^2}\sqrt{D_*(H,H)} .
$$
先在有限图对 $A_a(H)/c_e$ 使用该界，再按光滑紧支逼近取极限。以上得到 (1)。对固定有限组测试及系数落在紧区间内的线性组合，常数一致。以步长 $\delta$ 取 $p$ 次差商，误差由统一次高斯矩界为 $O_p(\delta)$，两份差商的差有 $O_p(\delta^{-p} e^{-b/E_0^2})$ 界。取 $\delta=e^{-b/((p+1)E_0^2)}$，再极化和使用分拆恒等式，即得各阶矩及累积量结论。

## 对应的范围

例如原 GG 归一流的[固定帐篷窗非零二点和正四阶见证](../gauge/family.md#共同结论)也传给齐次卷积余项。对该帐篷直接用 (7) 和特征函数差界即可，误差比 $E_0^2$ 小。原证明中的 $k\gtrsim E_0^2$ 和 $c_1\gtrsim(1+\ell^4)^{-2}$ 足以保持两个严格正下界。对归一余项，这给出了固定 $\ell$ 充分大时的非高斯性。没有由一条非零下界推出余项的隙。

将 (1) 代入[实际磁通的分解 (8)](separation.md#实际磁通的连续读数)，在固定磁标签、固定流阶以及有界的 XY 同列读数下，齐次卷积模型的裸磁通按弱耦合的全部幂次可用 XY 整数流加原 GG 真空磁通计算。允许带 $e^{-1}$ 的固定次幂损失。这里没有在固定 $e$ 下删去末层越窗误差，也没有说明全格 XY 与未改权 GG 自身是同一模型。要在固定 $e$ 精确辨认余项，可进一步按[逐层差额](branch.md)取 $\epsilon_\ell=0$，见[细格指数精度](trace.md)。其它方案有[增盒](box.md)或[细格标记输入](residual.md)。
