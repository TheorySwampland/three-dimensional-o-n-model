# 方差归一的实窗迫使零场二荷和三荷同时达到上界的量级

研究推导，待复核。三维最近邻铁磁单位球面，任意固定有限 $N\ge3$，取 $m_*(\beta)=0$ 的零场周期极限 $\pi$。记
$$
   T_0(i,j)=\pi(Y_iY_j),\quad X_R=\sum_{i\in Q_R} T_0(0,i),\quad
   b=\frac{\mathbf1_{Q_R}}{\sqrt{\pi X_{Q_R}^2}},\quad
   d_b=1-\pi(X_b^4)/3,\qquad \zeta=Y+\mathrm i Z .
$$
第一轴 $X$ 与 $Y,Z$ 正交，$X_{Q_R}$ 指盒内总和。取任意 $c,C>0$。若在趋于无穷的一列整数半径有
$$
                 d_b\ge c,\qquad X_R\le C R^{9/8},                 \tag{1}
$$
则 $X_R\asymp R^{9/8}$，且有 $c'>0$，在每个充分大的这种半径上，至少 $c' R^3$ 个不同位移 $c'R\le|v|_\infty\le R/c'$ 同时满足
$$
        \boxed{\qquad
          \pi(\zeta_0^k\bar\zeta_v^k)\asymp R^{-15k/8},
                          \qquad k=1,2,3 .
               \qquad}                                             \tag{2}
$$
这里四次亏损指盒内磁化，不对单点荷矩作非高斯假设。与[齐次场同阶推论 (9)](scale.md#三四分量的零场推论)的假设不同。只在一个方差归一窗上加场，因此可用[正交实窗比较](local.md)撤场，不需要 $N\le4$。

## 两端的磁化包络

第一条结论由[局部场腿桥 (4)](finite.md#取极限)给出。置
$$
    M=R^{-15/16},\quad u=M^{1/5},\quad R^3=u^{-16},\quad
            L_i=(1+|i|_\infty/R)^{-1},\qquad A_i^*=M L_i .
$$
在 $X_b$ 场下记实际磁化为 $M_i$，实际横向一轴二点为 $G_{ij}$。由[有限磁窗](local.md)与[零场行和](finite.md#取极限)，
$$
       M_i\lesssim A_i^*,\qquad
       G_{ij}\lesssim T_0(i,j)+A_i^* A_j^* .                         \tag{3}
$$
如先限 $i\in I=Q_{D R}$，$D$ 固定，对 $|j|_\infty\ge (2D+3)R$ 则 $G_{ij}\lesssim_D A_i^* A_j^*$。又对任意固定倍数盒 $J=Q_{D'R}$，
$$
              \sum_{i\in I,j\in J}G_{ij}\lesssim_{D,D'} R^6 M^2
$$
由固定倍盒和比较得到。

以下均在[局部场腿桥](finite.md#有界窗中构造桥)的有限周期图上做。固定 $R$，先选足够大 $l$，使桥出 $Q_l$ 的概率任意小，再取充分大的体积。可要求 (3) 及其推论在 $Q_l$ 内成立，放宽固定倍常数即可。确实 $l$ 已固定，局部读数取周期极限成立。$P'(1)=\mathcal B\asymp1$，$P'(1)-P''(1)\gtrsim1$，故 $\mathbb E_\sigma H_+\gtrsim1$。以下不取整个周期上的行和上界。

## 输出端

用[双端读数](scale.md#增量测度)的 $p<q$、$i=x_p,j=x_q$、段长 $dv$、$x,y,X,Y,A,B,U,V,W,T$ 和 $\mathcal D$，其中 $X,Y$ 在计算段内专指两个单位角磁化。置 $S_p=\max\{Q_{p,0},Q_{p,n}\}$，$Q_{p,q}$ 是释放闭区间后在 $x_p$ 的单位角二次谐波。按[局部桥 (2)](finite.md#有界窗中构造桥)和反向不变性，
$$
 \begin{aligned}
    \mathbb E_\sigma\!\sum_{p:x_p\in Q_l} S_p&\lesssim1,&
    \mathbb E_\sigma\!\sum_{p:x_p\in Q_l} S_p^2&\lesssim u^4,&
    \mathbb E_\sigma\!\sum_{p:x_p\in Q_l\setminus I} S_p
                                                   &\lesssim D^{-1/5}.
 \end{aligned}                                                      \tag{4}
$$
这是对 $(A_i^*)^{16/5}$ 和 $(A_i^*)^4$ 求和。限到桥全在 $Q_l$ 且 $\sum S_p\le K$，$K$ 取充分大，仍有 $\mathbb E_\sigma[H_+\mathbf1_{\rm 所限}]\gtrsim1$，由 $H_+$ 的二阶矩、(4) 和[紧性 (3)](finite.md#路径不会逃到周期远端)。然后取 $D$ 足够大，将 $H_+$ 中的访问限于 $I$。这只用 $\kappa_p\lesssim Q_{p,n}$。

对任意固定 $D_0$，令 $J_0=Q_{D_0R}$。有
$$
 \mathbb E_\sigma\sum_{p:x_p\in J_0}
        \max_{q:m_{pq}\le\delta u} Q_{pq}
                                \le C_{D_0}\delta\qquad (0<\delta<1).
                                                                    \tag{5}
$$
可含连续段内的截止点。用[连续截断式 (3)](maximum.md#沿激活过程积分)逐个输出点证明即可。原来的 $hM$ 分母换成 $\mathcal B$，分子按输出点求和。具体地，带末端转动中把 $h\sum_d K_{jd}$ 换成 $\sum_d b_d K_{jd}$，因场作用为 $\sum b_d X_d$，其它项不变。积分 $Q_i\,d\log m_i$ 在 $m_i\le 2\delta u$ 部分以及最终仍小的 $Q_i$ 两项，均至多为
$$
         C\delta u\,\mathcal B^{-1}
                          \sum_{i\in J_0} M_i^3\lesssim_{D_0}\delta .
$$
这里用该页 (4) 中的两份前缀费用，接回的是三条各自到实际场端的路。转动里对中间点求和仍可取全周期。只有输出点之和限制在 $J_0$，从而避开三次幂在全空间上的临界求和。

由 (4)、(5)，在上述 $\kappa$ 总量中可只取 $m_{p,n}\ge c_0u,\ Q_{p,n}\le C_0u^4$，仍有正下界。因此这些访问的 $m_{p,n}^4$ 的期望总和有正下界。只释放第 $p$ 次本身时，
$$
               \mathbb E_\sigma\sum_{p:x_p\in I} m_{pp}^4
                  \lesssim_D \mathcal B^{-1}\sum_{i\in I} M_i^4
                  \lesssim_D u^4 .
$$
这是[单次释放的估计](interval.md#起点与总量)，在同一点配回四条通到场的腿，不需要平移。故可从每个所取访问向前释放到终点，并只取 $x\ge c_0u/2$ 的 $d(x^4)$。所得 $\mathcal D$ 质量至少为正常数。在这些段上 $x\asymp u,\ A\asymp u^4,\ r_i\asymp1$，由 $A\ge X^4$。

## 输入端的远壳

保留 $i\in I$。先在 $j\in Q_l\setminus J$ 上做，$D'>2D+3$。沿用[混合平方和 (4)、(5)](../pressure/interval.md#指定跨线数)中对固定 $i,j$ 的估计。每条接回的场腿按实际位置 $d$ 乘 $b_d$。未归一前缀满足
$$
 P_i^\circ(w_j r_j^{-3} R_{p_0,q_0}^{[a]})
   \le C (A_i^*)^{p_0+1-a}(A_j^*)^{q_0+1-a}G_{ij}^a
                                     \qquad(q_0\ge2),              \tag{6}
$$
$r_j$ 为活动半径。这里 $p_0,q_0$ 是荷数，$a$ 是指定跨线数。确实用[指定跨线 (1)](coefficient.md#结论)，放回的两枚标签各自到场，其余的同价腿分别取端点自己的磁化上界。吸收度数时只要新旧磁化及横核的上界比较，固定若干入射键及本点场放大固定倍即可，见[局部比较](../pressure/cross.md#原模型中的指定跨线)。因 $G_{ij}\lesssim_D A_i^* A_j^*$，以 $p_0=q_0=2,3$ 代入混合平方和的两项，即有
$$
 \begin{aligned}
 \mathbb E_\sigma\sum_{\substack{p<q,\ i\in I\\j\in Q_l\setminus J}}
      \int\frac{(\partial_j x^2)^2}{B}\,dv
  &\lesssim_D \sum_{i\in I,j\in Q_l\setminus J}
                     (A_i^* A_j^*)^{16/5}
     \lesssim_D (D')^{-1/5}.
 \end{aligned}                                                      \tag{7}
$$
指数是 $3\cdot4/5+4\cdot1/5$，全段公式分母 $\mathcal B$ 已吸收。逐行 Cauchy，再用 $\sum_q S_q\le K$，得这部分四次增量期望至多为 $2K$ 乘 (7) 右边的平方根。具体地先以 $\sum_q\int B\,dv\le K$ 控制每行二次增量总和的平方，再以 $\sum_p S_p\le K$ 将二次增量变为四次。取 $D'$ 足够大可以丢掉这些输入。
## 近处及高横核的剔除

现在 $i\in I,j\in J$。同址 $i=j$ 用[附近释放](interval.md#附近的全部释放)中的逐点估计，总费用至多 $C\sum_{i\in I}M_i^4$。令
$$
            g=G_{ij}/M^2,\qquad \rho=C(2,-1)/(X^3 U).
$$
可只取 $\rho,g\le C_1$ 并保留正质量。说明如下。按[整桥权重 (3)](weight.md#不先指定磁化水平)的点态分解，
$$
        \rho\le Q_i/x^4+2L_2(i,j)/(T x^3).
$$
第一项已经有界。第二项积分用[带末端转动 (5)](transfer.md#在转动公式里保留一枚末端)，取测试 $m_i$，至多为
$C\mathcal B^{-1}\sum_{i\in I}P_i^\circ(m_i A_i)\lesssim1$，
这里 $A_i$ 带半径。故可先取 $\rho$ 有界。再用[八行乘积](weight.md#八行乘积中的参数)逐对估计，因 $x/u$ 已有正下界，得到
$$
      \mathcal D(\text{所留部分},i=i_0,j=j_0)
           \lesssim u^{32}(1+g)^{22/25}.                            \tag{8}
$$
具体地，该处的 $u^{-11/5}$ 不变，[四个前缀读数](volume.md#半径和度数)不除 $P_i(1)$ 后分别至多为
$C M^3(G_{ij}+M^2)^2,\ C M^6,\ C M^7,\ C M^7$。这里用 $M_i,M_j\lesssim M$，不需反向界，末端求和用 $b_d$，所有系数仍非负。按 $11,4,5,5$ 取几何平均后乘 $u^{-11/5}/\mathcal B$ 即为 (8)。在 $g>C_1$ 上用 $g^{22/25}\le C_1^{-3/25}g$ 求和，由 (3) 后的双和界，费用趋零。此后每一对位置的费用至多为 $C R^{-6}$。

## 两端同阶与撤场

在留下部分，按 (6) 及混合平方和证明，
$$
      \mathbb E_\sigma\sum_{p<q}
            \int\frac{(\partial_j x^2)^2}{B}\,dv
               \lesssim M^{32/5}R^6\lesssim1 .
$$
此处只计 $i\in I,j\in J,i\ne j,g\le C_1$。现可原样使用[选择两头](scale.md#选择两头)中从该页 (4) 起的逐行 Cauchy、(4)、(5) 在 $J$ 的版本。即去掉 $B>C_2u^4$、$y<\delta u$ 的段内部分，损失任意小。输入端还未完全释放，故 $a_j\le\sqrt\delta$ 的段长先按 $\sqrt\delta$ 计，其余用 $m_{qp}\le C\sqrt\delta u$ 及 (5)。由 $\rho\le C_1$ 的双角比较及两端计数，再取正质量有
$$
         r_j\asymp1,\qquad Y\asymp u,\quad B\asymp u^4,\quad
                         U\asymp u^2,\quad \partial_j x\asymp u^5 .
$$
按[从一条跨线到两条](scale.md#从一条跨线到两条)，该页 (5) 的积分现在用 (6) 上估为 $C u^2 R^6 M^6\lesssim1$，故还可保留正质量使
$$
                  T\asymp u^2,\qquad
                  R_{k,k}^{[k]}\gtrsim u^{2k^2}\quad(k=2,3).
$$
上述每一步都只在取上界时去掉桥的全程限制。对给定位置对，按[段内公式 (5)](bridge.md#相反的释放顺序)，所留 $\mathcal D$ 质量至多为
$$
             C u^{10-2k^2}\,P_i^\circ(w_j R_{k,k}^{[k]})
               \lesssim u^{10-2k^2} M^{2k+2}= R^{-6} .
$$
在总共 $O(R^6)$ 个位置对中，可以丢掉任一 $k=2,3$ 对应的中间读数小于 $\epsilon M^{2k+2}$ 的部分，费用至多 $C\epsilon$。亦可丢掉 $|i-j|_\infty<\epsilon R$ 的部分，费用至多 $C\epsilon^3$。故至少 $c R^6$ 对相距同阶的点上，两个读数都达到同阶。

如[保留真实荷矩](scale.md#原图的二荷和三荷)，用 Cauchy 将接回时的度数多项式只放在一份，再用[指定跨线 (1)](coefficient.md#结论)，
$$
     M^{2k+2}\lesssim P_i^\circ(w_j R_{k,k}^{[k]})
       \lesssim \left[M^{2k+2}
                  M_i M_j\langle\zeta_i^k\bar\zeta_j^k\rangle_1
                 \right]^{1/2}.
$$
现在 $T_0(i,j)\lesssim M^2,\ a_i,a_j\lesssim M$，后一组 $a$ 指零场行和。代入[有限窗撤场 (1)](local.md#正交场的两侧界)取 $p=2$，有场下界即给 $\langle\zeta_i^k\bar\zeta_j^k\rangle_0\gtrsim M^{2k}$。一次项由荷矩上界反推。对固定 $R$ 取体积子列保留同一组位置对，传入零场周期极限。每个位移最多出现 $O(R^3)$ 次，平移不变性给 (2)。
