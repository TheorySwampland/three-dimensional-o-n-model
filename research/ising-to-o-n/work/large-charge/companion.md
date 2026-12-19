# 临界横向磁化率给出二荷响应下界

三维最近邻铁磁 XY 模型取 $\beta_\chi$，全格先取齐次纵场 $h>0$ 的自由穷竭。记 $M=\langle\cos\theta_0\rangle_h$，$\chi=M/h$。考察同点及相邻点的两单位同号荷，
$$
 H_0(h)=\langle\cos(2\theta_0)\rangle_h,\qquad
 H_1(h)=\langle\cos(\theta_0+\theta_{e_1})\rangle_h .
$$
有只依赖模型的 $c>0$，对全部充分小的 $h>0$，
$$
 \boxed{\qquad \min\{H_0(h),H_1(h)\}\ge c/\chi(h).\qquad}              \tag{1}
$$
故[二荷响应](harmonic.md)中用以限制相位温度导数的量本身受到横向行和的约束。原有的 $H_1\ge M^4$ 可与 (1) 取大。特别地，在 $\chi M^4\to0$ 时，(1) 有发散的相对增益。

## 在逐点削弱中保留同号二荷

取任意有限自由图，普通边强度 $J_{ij}\ge0$，非负纵场 $0\le h_i\le1$。写 $C$ 为零场单分量核，$K$ 为带场横向核，$m_i=\langle\cos\theta_i\rangle_h$，$H_{ij}=\langle\cos(\theta_i+\theta_j)\rangle_h$。定义
$$
 b_i=h_i m_i+\sum_j J_{ij}H_{ij},\qquad
 c_* = \tfrac12 \exp(-1-\max_i\sum_j J_{ij}).
$$
逐项成立
$$
 \boxed{\qquad 0\le C-K\le c_*^{-1} K\operatorname{diag}(b) C.\qquad}  \tag{2}
$$
这将[横向逐步削弱 (1)](../lee/transverse.md)中的 $m_i m_j$ 换成 $H_{ij}\le m_i m_j$。

沿用该文的递推。每点取 $p_i\in[0,1]$，普通边和场改作 $p_i p_jJ_{ij}$ 与 $p_i h_i$，相应量以下标 $p$ 表示。令 $P(p)=\log Z_p(h)-\log Z_p(0)$ 为增加场后的对数配分增量。利用增场、增边的 Ginibre 比较，以及横向核随场下降，
$$
 \begin{aligned}
 0\le \langle s_i\cdot s_j\rangle_{p,h}-\langle s_i\cdot s_j\rangle_{p,0}
 &=H_{p,ij}-2(C_p(i,j)-K_p(i,j))\le H_{p,ij}\le H_{ij},\\
 0\le\partial_{p_i}P(p)&\le h_i m_i+\sum_j J_{ij}H_{ij}=b_i.
 \end{aligned}
$$
最后的 $H$ 比较可将全部纵场边接到一个公共幽灵点，用荷 $(1,1,-2)$ 的余弦。这一步才允许在任意已削弱的历史上统一保留原图的二荷读数。

具体地，将 $p_i$ 乘 $\sqrt s$ 得 $p'$，写 $R_h=Z_{p'}(h)/Z_p(h)$，同理有 $R_0$。则
$$
 2c_*\le R_h\le R_0\le1,\qquad
 R_0-R_h=R_0(1-e^{P(p')-P(p)})\le R_0 p_i b_i .
$$
取正算子
$$
 (\mathcal L f)(p,i)=\sum_y \frac{p_i p_y J_{iy}}2
       \int_0^1 R_h f(p',y)\,ds .
$$
对固定 $j$，定义 $D(p,i)=C_p(i,j)-K_p(i,j)$，$U_x(p,i)=p_x K_p(i,x)$。由[圆盘递推 (4)–(5)](../lee/transverse.md)，
$$
 D(p,i)\le p_i b_i C(i,j)+(\mathcal L D)(p,i),\qquad
 U_x(p,i)\ge c_*\mathbf1_{i=x}p_i+(\mathcal L U_x)(p,i).
$$
第一式来自将两递推相减，所有配分比的差付给 $p_i b_i$，剩下的零场递推为 $C_p(i,j)\le C(i,j)$。第二式将终点处的额外根号乘入 $p_x$。故取 $V=c_*^{-1}\sum_x b_x C(x,j) U_x$，有 $D-V\le\mathcal L^n D$。在固定有限图中此项趋零。事实上走 $n$ 步，若从各点分别出发 $k_x$ 次，仅保留每次出发的 $p$ 因子，再积分即至多 $\prod_x 2^{k_x}/k_x!$。乘总跳步权上界 $(\max_i\sum_y J_{iy}/2)^n$ 后，用 $\prod_x k_x!\ge n!/(\#\text{顶点})^n$ 即可。取 $p\equiv1$ 得 (2)。

## 先取热力学极限

在三维有限自由盒取常数场 $h\le1$，此时 $c_*$ 可统一取 $e^{-1-6\beta_\chi}/2$。由 Ward 等式及 Ginibre 比较，$K$ 的最大行和至多 $M/h$，而 $b_i\le hM+6\beta_\chi H_1(h)$。若 $S$ 是零场 $C$ 的最大行和，(2) 得
$$
 S\le \chi+c_*^{-1}\chi(hM+6\beta_\chi H_1(h))S .
$$
固定 $h$ 后由临界零场磁化率发散，随盒穷竭有 $S\to\infty$，故
$$
 c_*\le M^2+6\beta_\chi\chi H_1(h).
$$
再令 $h$ 充分小。由[零剩余刚度与零磁化](../continuity/onset.md)得 $M\to0$，可以吸收 $M^2$。由 Ginibre 的余弦协方差非负，
$$
 H_0(h)=\langle\cos(\theta_0+\theta_{e_1})\cos(\theta_0-\theta_{e_1})\rangle_h
 \ge H_1(h)\langle s_0\cdot s_{e_1}\rangle_h\ge c H_1(h),
$$
最后保留单边即可。这证明 (1)。事实上有序相也可直接用 $H_1\ge M^4$ 得到这一弱下界，而在磁化率有限的无序区间，(1) 在 $h\downarrow0$ 时不成立。

## 在正场体积有界时

若[横向二阶矩体积](../lee/volume.md) $Q(h)=hM\xi^3$ 在零附近有界，取[单步谱降幅 (1)](exponent.md)的 $0<\eta<1/2$。则
$$
 \chi\le C\xi^{2-\eta}\le C(h^2\chi)^{-(2-\eta)/3},\qquad
 \chi\le C h^{-(4-2\eta)/(5-\eta)},\qquad M\le C h^{(1+\eta)/(5-\eta)}.
$$
因此在这一附加条件下，
$$
 \boxed{\quad
 \min\{H_0(h),H_1(h)\}\ge c h^{(4-2\eta)/(5-\eta)}
 \ge c' h^{-6\eta/(5-\eta)}M^4 .
 \quad}                                                              \tag{3}
$$
没有假设二荷临界指数存在。这里控制的是二荷响应的下界。要改善用二荷响应得到的温度宽度，仍需独立控制其上界。
