# 三半覆盖和保留弱端行和的升阶

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[非零全格距磁极限 W](../normalization.md)和[标准柱曲率上界 H](../../os/vector/twist.md)。沿用[一座盒上增加谐波次数](multiple.md)的符号。把[独立平移给出的三半覆盖下界](../screening/translate.md#结论)用在原路上，再对去场的单根响应用纪录的实际行和。

## 结论

若[固定剂量环检验 U](../winding/replace.md)失效，置 $q=3/2-\Delta$。对一切整数 $j\ge0$，
$$
 \boxed{\begin{aligned}
         \lambda_{j+1}&\le p_j+q,\\
         \lambda_{j+b}&\le p_j+\Delta+q(b-1)^2\qquad (b\ge2).
  \end{aligned}}                                                    \tag{1}
$$
$\lambda$ 是[硬端谐波一致指数](../smoothing/ladder.md)，$p$ 是[同号团主幂](../multiplication/exponent.md)，$p_0=0$。特别 $q<1$。在[两凸共轭之差](slope.md#增量与重数)中，
$$
            D(\theta)\ge \theta^2/(4q)+\theta-O(1)
                           \qquad(\theta\to+\infty).               \tag{2}
$$
这与[原来的 (2)](multiple.md#结论)同样由选择整数 $b$ 得到。

## 由整条路选出许多覆盖盒

用[一荷纪录 (3)](multiple.md#选取原图和磁窗)的 $m=m_h(x)$、$A(s)$ 与到场实际路 $\mu$。令 $E=Q_{5s}\setminus Q_{3s}$，$K$ 为充分大的固定整数，$d=\lfloor s/K\rfloor$。有
$$
             \mu\{N_d(P_{\rm path}\cap E)\ge c K^{3/2}\}
                                                      \ge m/2,      \tag{3}
$$
$P_{\rm path}$ 指整路支撑。确实以固定多座半径 $r_0=\lfloor s/200\rfloor$ 的格盒覆盖 $\partial Q_{4s}$。每条路至少经过其中一座，每座的八倍盒在 $E$ 内，六十四倍盒完整且不触 $x,h$。在每座上用[三半覆盖 (1)](../screening/translate.md#结论)。该式的费用 $m_{h+Q_{16r_0}}(x)$ 由把 $Q_{6s}$ 全钉正上盖，故至多 $C m$。先在有限张表上选小例外概率，再固定覆盖下界常数，即得 (3)。

用步长 $d$ 的半径 $d$ 格盒覆盖 $E$，取所有碰到 $E$ 的盒，数量至多 $C K^3$。与 (3) 同时可令路在所入的每座大盒上都满足下述要求。为每座大盒照[两个磁窗 (4)](multiple.md#选取原图和磁窗)设 $U,V$，$R=\lfloor\delta s\rfloor$，$\delta$ 足够小，令
$$
                   F=C_h(jU-jV)\gtrsim_j
                           (a_d a_R)^j K^{-p_j}.
$$
所有新中心仍有固定正倍 $s$ 的完整缓冲，窗和需要的内壳都在 $Q_{6s}$ 内且远离 $h$，所以该下界仍一致。固定 $K$ 后送 $s\to\infty$，按同文[全表损失及分层](multiple.md#大多数被选小盒未被附加路访问)，可在至多 $m/4$ 的例外外使全部大盒的余图磁矩至少为 $F/2$。

每条留下的路至少命中 $c K^{3/2}$ 座大盒。对**每座**命中的大盒分别取 $L=\lceil K^\epsilon\rceil$、$l=\lfloor d/L\rfloor$，$\epsilon>0$ 任意固定，在距大盒中心 $2d$ 至 $4d$ 间选出至少 $c L$ 座所入的小盒 $J$。各次都可按首次接近大盒的路段选取。对该大盒的读数把 $jU-jV$ 展为实际路表 $\rho$，总质量 $F$。记 $E_J$ 为这批路全避 $16J$，$p$ 为其余振幅，$H_J(p)$ 为在 $p$ 图中 $x$ 到 $h$ 的实路命中 $J$ 的质量。仍用前引分层与换序，每一对大盒、小盒单独放开入选条件，可得
$$
      \sum_{\text{大盒},J} \frac1F\int\mathbf1_{E_J}
                         H_J(p)/m\,d\rho\ \gtrsim K^{3/2}L .        \tag{4}
$$
所有候选中心的十倍小盒重数有常数上界，因每一大盒中使用步长 $l$，同一位置只在固定多座大盒的五倍盒内。没有要求各大盒共用同一份附加路。

## 按原图的一行给小盒加权

记 $v_l=l^3a_l$。对每座候选小盒定
$$
      B_J=(KL)^{-\Delta}
              +\frac{A(s)}{m v_l}\sum_{i\in10J} G(x,i).
$$
在 $E_J$ 上有
$$
       m_J^p(x)\le m_J(x)\le m B_J,\qquad
       \sum_{\text{大盒},J} B_J\lesssim (KL)^{3-\Delta}.             \tag{5}
$$
首式用原图上的[单根纪录 (3)](../screening/half.md#假定单根比较有无界损失)及 $A(l)\le A(s)$。次式用候选数上界 $C(KL)^3$、重数及原图行和，再用每个固定 $K,L$ 在 $s$ 充分大时 $v_s/v_l\le C(KL)^{3-\Delta}$。常数对 $K$ 一致，起始格距可依赖 $K$。

由 (4)、(5)，至少有一对大盒和候选 $J$ 使
$$
       \int \mathbf1_{E_J} H_J(p)/m\,\frac{d\rho}{F}
               \ge c B_J t,\qquad
       t= K^{-(3/2-\Delta)} L^{-(2-\Delta)} .                      \tag{6}
$$
特别 $t\le B_J$，因为 $2\Delta<3/2$。下文固定这对盒，不再对各盒取并。

## 同一份 $B_J$ 用于两种配偶

令 $o$ 为缩 $J$ 后的自由角，写
$$
       h_0=H_J(p)/m,\qquad
       w=C_h^{p,*}(o),\qquad D_n=C_h^{p,*}(no-x).
$$
只在 $E_J$ 中用这些量。由[一枚活动腿的命中 (1)](../report/gate.md#保留一枚真标记的估计)、相对角与一荷比较及 (5)，
$$
           h_0\le C B_J w,\qquad D_2\ge m h_0,\qquad
                       D_1\le C m(B_J+w).                           \tag{7}
$$
中式是[缩点后的反向两荷 (3)](../screening/charge.md#在命中的小盒留下两枚正荷)。末式中，$o,x$ 的直配至多付撤场二点，即 $m_J^p(x)$。二者分别接场的部分先读 $o$ 的实路，付 $w$，再在余图恢复 $x$ 的磁化，上盖为 $m_{Q_{6s}}(x)\lesssim m$。这一步没有把单独的真横核按振幅单调放大。

$b=1$ 时由 (6)、(7) 立得
$$
                       \int \mathbf1_{E_J} w\,d\rho\gtrsim t F.
$$
按[接线后恢复配偶 (9)–(10)](multiple.md#保留配偶回到初图)，右侧主项可由 $C C_h^*(o+jU-jV)$ 上盖，因不出现 $x$，最终得
$$
                       tF\lesssim_j (a_d a_R)^j
                         W_{j+1}(20d,\lfloor R/2\rfloor).           \tag{8}
$$

$b\ge2$ 时，令 $E'_J=E_J\cap\{h_0\ge c B_J t/2\}$，$c$ 如 (6)，故在此事件上的 $h_0$ 积分仍至少为 $c B_J t F/2$。在 $E'_J$ 有 $w\gtrsim t$。用[双份 Ginibre 升阶 (7)](multiple.md#在一份余图上增加谐波次数)的首行，
$$
    D_b/m \gtrsim_b
       h_0^{b-1}\,\frac{w^{(b-1)(b-2)}}{(B_J+w)^{b-2}}
       \gtrsim_b h_0^{b-1}\,\frac{t^{(b-1)(b-2)}}{B_J^{b-2}} .
$$
最后一个分式关于 $w$ 不减，且 $t\le B_J$。在 $d\rho/F$ 下对 $\mathbf1_{E'_J} h_0$ 作 Jensen，再用接线后恢复配偶，
$$
       B_J\,t^{(b-1)^2} F
       \lesssim_b \frac1m\int\mathbf1_{E_J} D_b\,d\rho
       \lesssim_{j,b} (a_d a_R)^j
                         W_{j+b}(20d,\lfloor R/2\rfloor).           \tag{9}
$$
代入 $B_J\ge(KL)^{-\Delta}$ 与 $F$ 的下界，让 $K$ 无界，最后 $\epsilon\downarrow0$，(8)、(9) 即给 (1)。

同样证明中，如能将 (3) 的覆盖指数 $3/2$ 换为 $d_*\in[3/2,3-2\Delta]$，则 (1) 中 $q$ 可换成 $3-d_*-\Delta$，只改 (4) 的右端和 (6) 的 $K$ 幂。这里尚未将 (3) 提升到真实时间的维数 $3-D_2$，也未由 (2) 排除两种斜率序列的差异。
