# 标记路的径向导数与余项

以下给出小场低频比较的一项精确分解。有限 XY 铁磁图，所有格点场为 $h(1,1)/\sqrt2$，$s=h/\sqrt2>0$。沿用[角度输运](transport.md)及[互伴随式](adjoint.md)，尤其 $\ell_i=r_i=s$，$v_i=M_iN_i$。取 $0\le f_i\le1$，令
$$
 \begin{aligned}
      A&=\sum_i a_iM_i,\qquad B=\sum_i b_iN_i,\qquad
          \chi_X=f^{\mathsf T}K^1 f,\qquad \chi_Y=f^{\mathsf T}K^2 f,\\
      u_i&=M_i[s f]/M_i,\qquad z_i=N_i[s f]/N_i,\qquad
      T_i=\partial_i(B-A).
 \end{aligned}
$$
这里 $s$ 作标量，$A,B$ 是给定象限角后的两个坐标均值和。记 $K_h$ 为原图空轴横向核，$L_h$ 为原图纵向截断二点，$\mathcal J_h(i;j,k)=-\partial_{h_i} K_h(j,k)$。以下协方差未标下标时都在真实象限角律中计算。两套标记核的期望都等于 $K_h$。

## 一次输运后的精确式

置 $p=\operatorname{Cov}(\chi_X,A)$，$q=\operatorname{Cov}(\chi_X,B)$。则
$$
 \begin{aligned}
    q&=\frac1{\sqrt2}\partial_h(f^{\mathsf T}K_h f)\le0,\\
    2s^2(p-q)&=\mathbb E\sum_i v_i u_i z_i T_i\ge0,\\
    p+q&=\tfrac12\operatorname{Cov}(\chi_X+\chi_Y,A+B).
 \end{aligned}                                                      \tag{1}
$$
从而
$$
 \boxed{\qquad
  \frac{h^2}{\sqrt2}\sum_{i,j,k} f_jf_k\mathcal J_h(i;j,k)
   =\tfrac12\mathbb E\sum_i v_i u_i z_i T_i
       -\frac{h^2}{4}\operatorname{Cov}(\chi_X+\chi_Y,A+B).
       \qquad}                                                       \tag{2}
$$
第一项是有符号差的正表达，第二项是两个交换坐标不变的读数的协方差。仅由非负性不能省略后者。

第一式的证明只改第二根轴上全部场，保持第一轴场和 $t$ 不动时 $K^1$ 不变。平均的核由于场同向，是场强 $\sqrt{\ell^2+r^2}$ 下的横向核。对 $r$ 求导给第一式，符号用[正场横向单调性](../../lee/partner.md#两个配对终点)。第二式在[输运 (2)](transport.md#结论)取 $d=e=s f$ 和 $F=B-A$，再利用交换对称性。$T_i\ge0$ 由两套条件均值的单调性。第三式仍用交换对称性。

当 $f=1$ 时，$u_i=z_i=1$，$\chi_X+\chi_Y=(A+B)/s$，故余项一定消耗而不增加左侧。一般 $f$ 时未证明同一符号。

## 与局部二阶目标的关系

在三维有序相小正场中，[符号条件协方差](field.md)给每个 $p_0<\infty$ 一致的 $\|T_i\|_{p_0}$ 上界。这里可在无限体积中将 $T_i$ 理解为对所有位置的条件均值导数的和。事实上对距离超过一的各项，该文 (7) 给 $L^{p_0}$ 范数的拉伸指数尾，近项有统一上界。于是对任一有限位置集 $D$ 和 $0<\epsilon<1$，
$$
 \frac1{|D|}\sum_{i\in D}\mathbb E(v_i u_i z_i T_i)
   \le C_{\beta,\epsilon}
       \left(\frac1{|D|}\sum_{i\in D}\mathbb E(v_i u_i^2)
                                                        \right)^{1-\epsilon}.
                                                                    \tag{3}
$$
这是 Hölder 不等式及 $0\le v_i,u_i,z_i\le1$，并对两个轴取对称平均。若用有限图，(3) 的常数可直接取
$\left(|D|^{-1}\sum_{i\in D}\mathbb E T_i^{1/\epsilon}\right)^\epsilon$。
特别地，如果有 $\mathbb E_D(v_i u_i^2)\lesssim \delta^{1+\eta}$，$\delta=hR^2\le1$，则可取充分小的 $\epsilon$ 使 (3) 右侧仍是 $\delta$ 的高于一次的幂。该估计只在所选 $D$ 上，不是对全部起点 $i$ 的求和。

## 低频端需要的量级

写 $f_R=\mathbf1_{Q_R}$，$D_R(h)=-\partial_h(f_R^{\mathsf T}K_h f_R)$。一个足够的估计是对某个 $\eta>0$，
$$
          h^2 D_R(h)\le C R^3 (hR^2)^{1+\eta}
                            \qquad(0<h\le R^{-2}).                 \tag{4}
$$
事实上除 $h^2$ 后从零积分到 $\lambda/R^2$ 并除 $R^5$ 得
$$
       R^{-5} f_R^{\mathsf T}(K_0-K_{\lambda/R^2}) f_R
                             \le C' \lambda^\eta,\qquad 0<\lambda\le1.
$$
$K_0$ 在这里指正向零场纯态的横向核，固定有限窗先按 $h\downarrow0$ 传递。由[弱场二阶矩](mass.md)和[零场磁窗](../spin-wave.md)先送 $R$ 再送 $\lambda$，即得 $A_T=m^2/\rho$。盒指示可用热场横核由零场横核逐点支配与零场格林界作光滑逼近。目前 (2)–(3) 没有给出 (4)。
