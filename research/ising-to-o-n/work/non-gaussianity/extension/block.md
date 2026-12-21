# 以两侧的真实自由精度替换内部 Bethe 项

**研究推导，待复核。** 用[带符号的电荷配对](signed.md)把[全图净流比较](bethe.md)改成仅在割上展开。允许任一侧有圈，边作用 $J_e\operatorname{Re}(z_x\bar z_y)$，$J_e\ge0$，零场、自由边界，单位圆自旋。以下比较中**双方内部都用真实自由二点**。

记
$$
 \begin{gathered}
        G=\begin{pmatrix}F&C\\C^{\mathsf T}&H\end{pmatrix},
        \quad B=G^D,\quad A=G^S,\quad
        G_0=\operatorname{diag}(B,A),\\
        u_e=I_1(J_e)/I_0(J_e),\qquad
        k_e=u_e/(1-u_e^2),\qquad K=(k_{ia}:i\in D,a\in S),\\
        d_x=\sum_{\substack{e\ni x\\e\text{ 跨割}}}k_e u_e,\qquad
        D_0=\operatorname{diag}_{i\in D}d_i,\qquad
        S_0=\operatorname{diag}_{a\in S}d_a .
 \end{gathered}
$$
非边的 $k$ 为零。定义
$$
    P_*=\begin{pmatrix}B^{-1}+D_0&-K\\-K^{\mathsf T}&A^{-1}+S_0\end{pmatrix},
    \quad M=G_0-G_0 P_*G,\qquad R=G_0(P_*-P_*GP_*)G_0 .
$$
$P_*$ 相对 $G_0^{-1}$ 只加上各割边对应的精度修正。

## 两个逐项符号

对任意割、任意强度都有
$$
         \boxed{\qquad M\ge0,\qquad R_{DS}\le0 .\qquad}             \tag{1}
$$
这里 $M$ 可以不对称，$R$ 对称。具体写出从 $D$ 出发的两项，
$$
 \begin{aligned}
  M_{DD}&=B-F+B K C^{\mathsf T}-B D_0 F ,\\
  M_{DS}&=B K H-C-B D_0 C,\\
  R_{DS}&= M_{DS}(I+S_0 A)-M_{DD}K A .
 \end{aligned}                                                     \tag{2}
$$
(1) 还可带上一个确定的余项，见 (5)。在割只含一条桥时 $M=R=0$。本页没有断言 $P_*\preceq G^{-1}$ 或 $R\succeq0$。前一种不等式的一般版本会蕴含[已否定的有符号删点](../../large-charge/signedfailure.md)。

### 保留侧

沿用[净流比较](feedback.md#只在割上用净流)的 $n,p,q,\sigma,b(n),Z$。沿 $i\to a$ 读取割边净流 $n_e$，$p_i,q_a$ 分别为两侧的入射割边净流总和。$r^e_l=I_{l-1}(J_e)/I_l(J_e)$ 只用于正边。取
$$
       \lambda_i(n)=\sum_{e\ni i} k_e(r^e_{n_e}-u_e),\qquad
       \lambda'_a(n)=\sum_{e\ni a} k_e(r^e_{n_e}-u_e),
$$
只对割边求和。[单边比值的第一差分](feedback.md#单边比值的两个差分)保证
$$
                  \lambda_i(n)\ge p_i,\qquad \lambda'_a(n)\ge q_a.
$$
这些数本身可以为负。用 $M_D^0,M_S^0$ 表示自由字期望。固定 $x\in D$，定义
$$
 \begin{aligned}
    L_y(n)&=B_{xy}M_D^0(-p)
       +\sum_i B_{xi}\lambda_i(n)M_D^0(i-y-p)-M_D^0(x-y-p)
             &&(\sigma(n)=0),\\
    U(n)&=\sum_i B_{xi}\lambda_i(n)M_D^0(i-p)-M_D^0(x-p)
             &&(\sigma(n)=1).
 \end{aligned}
$$
将[带符号配对 (1)](signed.md)分别用于 $p+y$ 和 $p$，得 $L_y(n),U(n)\ge0$。这一步需要保留负电荷的全重数。换割边指标得到
$$
 \begin{aligned}
  Z M_{xy}&=\sum_{\sigma(n)=0} b(n) L_y(n)M_S^0(q),\qquad y\in D,\\
  Z M_{xs}&=\sum_{\sigma(n)=1} b(n) U(n)M_S^0(q-s),\qquad s\in S .
 \end{aligned}                                                      \tag{3}
$$
确实 $b(n)r^e_{n_e}=b(n-\mathbf1_e)$，减去 $u_e$ 的项不移动净流，故产生 (2) 中两项带 $D_0$ 的修正。交换两侧即可证 $M\ge0$。

### 删除侧

对 (3) 第二式使用带符号配对
$$
   M_S^0(q-s)\le \sum_a q_a A_{as} M_S^0(q-a)
        \le \sum_a \lambda'_a(n) A_{as}M_S^0(q-a).
$$
因 $U(n)\ge0$，可以直接代入。$\lambda'_a$ 的 $-d_a$ 给出 $-(M_{DS} S_0 A)_{xs}$。其余按割边 $e=ia$ 置 $m=n-\mathbf1_e$，有
$$
  L_i(m)-U(n)=B_{xi} M_D^0(-p(m))
               \big[1-k_e(r^e_{m_e+1}-r^e_{m_e})\big].             \tag{4}
$$
定义 $D\times S$ 矩阵 $Q$，在割边上的值为
$$
        Q_{ia}= k_e\left[1-k_e\mathbb E_{\rm vac}
                                   (r^e_{m_e+1}-r^e_{m_e})\right],
$$
其他位置取零。真空概率为 $b(m)M_D^0(-p(m))M_S^0(q(m))/Z$，关于反号对称，故[第二差分](feedback.md#单边比值的两个差分)给出 $Q\ge0$。代回 (4)，剩余 $L_i$ 的项用 (3) 第一式恢复，得到
$$
       \boxed{\qquad
          M_{DS}(I+S_0 A)\le (M_{DD}K-B Q) A .
           \qquad}                                                \tag{5}
$$
这证明 $R_{DS}\le-B Q A$。式 (5) 按原次序成立，右乘 $(I+S_0 A)^{-1}$ 一般不能保持逐项不等式。

## 对正源的用法与限制

取 $g\ge0$ 支在 $D$，设
$$
       p=B g,\qquad w=g+D_0p,\qquad h=K^{\mathsf T}p,\qquad
       Y=w^{\mathsf T}z_D-h^{\mathsf T}z_S .
$$
(3) 给出 $\mathbb E Y\bar z_y\le p_y$ 于 $y\in D$，$\mathbb E Y\bar z_s\le0$ 于 $s\in S$。此外
$$
      \mathbb E |Y|^2
          =w^{\mathsf T}p-g^{\mathsf T}M_{DD}w
                               +g^{\mathsf T}M_{DS} h .            \tag{6}
$$
例如若有 $t\ge0$ 支在 $S$ 使
$$
                 (I+S_0 A)t\ge h,\qquad K A t\le w,
$$
则由 (5) 得
$$
      \mathbb E |Y|^2\le w^{\mathsf T}p-g^{\mathsf T}B Q A t
                          \le w^{\mathsf T} B w .
$$
第一次比较可用于有符号试探势的变分对偶。与[原来用自由核传播的误差](../../large-charge/feedback.md#正源预测与超额项)相比，两侧同时出现了割边对角修正。这里的充分条件要求源在割边内端有足够的权。当所给 $w$ 深入保留区时，$g=(I+D_0 B)^{-1}w$ 未必非负，不能直接按上述方式使用 (6)。这仍未给出[临界正源障碍 (15)](../../large-charge/positiveobstacle.md#与随机删点的关系)。
