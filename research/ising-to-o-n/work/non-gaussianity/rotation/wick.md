# 再放大一次后的磁二次投影

**研究推导，待复核。** 用[固定场强的平方等式](rate.md)的单一 Yukawa 核、条件 XY 图、$q,h,u$ 等测试。记
$$
    x_g=X_g^\circ,\quad m_g=\widehat x_g,\quad
    Z_t=tR=t^2(\widehat{Y_h^2}-\langle Y_h^2\rangle_t)-t x_u ,
    \qquad \sigma^2=G(h,h).
$$
$Z_t$ 指误差，未用坐标以下另记作 $U_j$。以下极限先热力学、格距，再 $t\to\infty$，可以在已有的共同聚点上取。$k,l$ 是支在 $\{f>0\}$ 内的任意固定实光滑紧支磁窗，$p_k=G*k$。

## 两个纵向测试

有
$$
 \boxed{\begin{aligned}
   \lim\mathbb E_t Z_t x_k x_l
       &= \langle k,Hl\rangle ,\\
   H(y,z)&=-G(y-z)\big(q(y)-q(z)\big)^2 .
 \end{aligned}}                                                       \tag{1}
$$
另外
$$
    \lim\mathbb E_t Z_tY_kY_l=\int (u/p)p_kp_l,\qquad
             \mathbb E_t Z_t U_{j,k}U_{j,l}\longrightarrow0          \tag{2}
$$
对任一未用轴 $U_j$ 成立，后式允许任意紧支实窗。不同颜色之间的交叉项为零。

由原图 W 及纵向中心化，固定 $t$ 先取格距后，
$$
 \begin{aligned}
   \mathbb E_t Z_t x_k x_l
     &=-t\mathbb E_t[(m_k S_l+m_l S_k)Y_h^2]
             -\mathbb E_t[S_k S_l(Y_h^2-\widehat{Y_h^2})] .
 \end{aligned}                                                       \tag{3}
$$
这里 $S_k=t(x_k-m_k)$。按[条件角图的混合累积量](../longitudinal/conditional.md#读出两个横向磁端)，
$$
 \begin{aligned}
        \widehat{S_kY_h^2}&\longrightarrow -\int k p q^2 ,\\
     \mathbb E_t[S_kS_l(Y_h^2-\widehat{Y_h^2})]
                         &\longrightarrow 2 G(kq,lq).
 \end{aligned}
$$
确实条件均值 $\widehat S_k$ 为零，单根 $Y$ 的条件混合矩为零，所以第二行就是两纵两横累积量。所有 $S,B$ 的固定矩有界，见[条件误差的次数估计](../longitudinal/conditional.md#条件累积量的次数限制)。

使用 $S_l=\widehat B_l-B_l$，其中 $B_l$ 是[纵向张量误差](rate.md#固定场强的平方等式)。由磁链，$\mathbb E_t x_k B_l Y_h^2=0$，因中心平移后只余一个零场奇磁词。因此
$$
      t\mathbb E_t m_k S_lY_h^2
            =t\mathbb E_t m_k\widehat B_l Y_h^2+
                           \mathbb E_t S_k B_l Y_h^2 .
$$
第一项等于 $\sigma^2\mathbb E_t S_k S_l+\mathbb E_t m_k\widehat B_l W_a(h,h)$，这里用 $\mathbb E_t x_k B_l=0$。后一个期望中可用 $x_u$ 替换 $W_a(h,h)$，因为[首阶误差](projection.md#两个非负误差)在二阶范数趋零。再用 $m_k=x_k-S_k/t$ 及 $\widehat B_l=B_l+S_l$，得到极限 $\int (l/p)p_k p_u=\int l p_k q^2$。确实 $S_l$ 与两个 $m$ 的乘积正交，$B_l$ 对两根纵窗的配对由磁链计算。

第二项用 $B_l=\widehat B_l-S_l$。$\mathbb E_t S_k\widehat B_lY_h^2\to0$，因为 $\widehat{S_kY_h^2}$ 趋于常数且 $\widehat B_l$ 中心化。余下为 $-\sigma^2\mathbb E_t S_k S_l-2G(kq,lq)+o(1)$。所以
$$
               t\mathbb E_t m_k S_lY_h^2
                      \longrightarrow\int l p_k q^2-2G(kq,lq).
                                                                    \tag{4}
$$
代回 (3) 即得 (1)。对 (2) 第一式，只需 $\mathbb E_t W_a(h,h) W_a(k,l)$ 和[极化投影](projection.md#极化零点和更大块)。对补块的 $U_j$，给定振幅后独立，可把 $\widehat{Y_h^2}$ 换成 $Y_h^2$ 再用 W。

## 纵向二次型的范数

用 $G(x)=c e^{-m|x|}/|x|$，$L=G^{-1}=a_0(-\Delta+m^2)$，$a_0=1/(4\pi c)$，置 $b=2 a_0|\nabla q|^2$。记 $\|r\|_*^2=(r,r)_{G^2}$，$Q_X(r)=\tfrac12\int r{:x^2:}$，$Q_Y,Q_{U_j}$ 同理，Wick 取中心场。令 $\mathcal H_X$ 为纵向二阶 Wick 子空间中与 (1) 的 $H$ 对应的向量，即同 $x_k x_l$ 配对给 $\langle k,Hl\rangle$。有
$$
 \boxed{\qquad
      \|\mathcal H_X\|_2^2=\tfrac12\|b\|_*^2,\qquad
           \langle\mathcal H_X,Q_X(v)\rangle=0
                            \quad(v\in C_c^\infty).
          \qquad}                                                   \tag{5}
$$
下面给一个不需把不同位置的奇核在对角上直接相乘的证明。

令 $H'=L^{1/2}HL^{1/2}$。这是 Hilbert–Schmidt 算子。确实 $H$ 在对角附近为 $O(|x-y|)$，各一次导数有界，两位置的混合一阶导数为 $O(|x-y|^{-1})$，平方局部可积。无穷远处至少一端在 $q$ 的紧支中；无质量时另一端导数给 $O(|x-y|^{-2})$，有质量时有指数尾。故在两位置各用一份能量可积，等价于所说的算子范数有限。$L_x L_y H$ 作为分布支在 $\operatorname{supp}q\times\operatorname{supp}q$，因为在任一位置离开该支撑时 $H$ 对该位置满足齐次方程。分开卷积紧支光滑近似单位后，按 Fourier 能量收敛，再用有限个乘积测试逼近。所以 $\mathcal H_X$ 可只在 $\{f>0\}$ 内的纵窗上读出，平方范数为 $\tfrac12\operatorname{tr}(H'^2)$。$Q_X(v)$ 的相应矩阵是 $G^{1/2}vG^{1/2}$。给 $Q_X(v)$ 先作磁窗点分裂，内积是 $H$ 对角平滑值的一半按 $v$ 积分，趋于零。因此 (5) 的正交性成立。

令
$$
       U=L^{1/2}qG^{1/2},\qquad
         T=U-U^*=G^{1/2}[L,q]G^{1/2},\qquad S=(U+U^*)/2 .
$$
$q$ 表乘法。$U$ 有界，因在能量空间乘光滑紧支函数有界，无质量时用三维齐次 Sobolev 嵌入。$H=2qGq-q^2G-Gq^2$ 和 $[[L,q],q]=-b$ 给出
$$
       H'+B_0=-2T^2,\qquad
       B_0=G^{1/2}b G^{1/2}=-[T,S]-T^2 .
$$
可先对光滑源作能量配对，或直接用 $H'=2UU^*-U^2-(U^*)^2$。$B_0$ 是 Hilbert–Schmidt，平方范数为 $\|b\|_*^2$。所以 $T^2$ 也为 Hilbert–Schmidt，$T$ 为紧斜自伴算子，$[T,S]$ 为 Hilbert–Schmidt。在 $T$ 的复正交特征基上，$[T,S]$ 的全部对角元为零，故 $\operatorname{tr}(T^2[T,S])=0$。不必把 $T^3$ 当作迹类。由此
$$
          \|H'\|_{\rm HS}^2
             =\|[T,S]-T^2\|_{\rm HS}^2
             =\|[T,S]+T^2\|_{\rm HS}^2=\|B_0\|_{\rm HS}^2 .
$$
这就得到 (5) 的常数。
