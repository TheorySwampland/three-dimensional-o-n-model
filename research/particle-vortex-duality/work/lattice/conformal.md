# 短距物质流和热场的联合共形律

**研究推导，待复核。** 使用[三场短距律](combined.md#结论)中的 $K_*,T_*$。这里用 $F$ 表示 Euclidean 相似变换和球面反演产生的三维 Möbius 变换，写 $DF=\lambda O$，$\lambda>0$，$O$ 正交。所有测试紧支，支撑避开相应变换的极点。实联络按一形式推前
$$
            (F_* b)(F x)=\lambda(x)^{-1}O(x)b(x).
$$
热源按
$$
            (F_\# f)(F x)=\lambda(x)^{-2} f(x)
$$
变换。以下用 $\sigma=\operatorname{sgn}\det O$ 记定向。因流的反号本身为对称性，两场单独考虑时不必给一形式再乘定向号。

## 结论

有联合等律
$$
         \boxed{\big(K_*(F_*b),T_*(F_\# f)\big)
                       \ \overset d=\ \big(K_*(b),T_*(f)\big).}     \tag{1}
$$
允许任意有限组测试，等价于物质流尺度维数二，热场尺度维数一。与[角场的标量律障碍](inversion.md)不同。只用到无质量复标量的行列式和[局部平方恢复](quadratic.md#局部公式)。不把三维布朗回路测度本身当成共形不变的路径测度。

## 线性物质流

平移、正交与伸缩已有[完整短距律](../gauge/connection.md#结论)。另证 $\iota x=x/|x|^2$ 即已足够，以下用拉回形式 $\iota^*$，等于推前。$\lambda=|x|^{-2}$，$O(x)=1-2xx^{\mathsf T}/|x|^2$。

在标量 $\dot H^1$ 上取 Kelvin 变换
$$
             U\phi(x)=|x|^{-1}\phi(\iota x) .
$$
它是酉算子，且有
$$
       \|(\nabla+i u\,\iota^* b)U\phi\|_2^2
                  =\|(\nabla+i u b)\phi\|_2^2,\qquad u\in\mathbb R .
$$
确实在避开原点的光滑紧支函数上展开，含 $|x|^{-1}$ 导数的项只读普通 $|\phi|^2$ 及其导数，由该因子调和而分部抵消。其余按 Jacobian 换元。原点的截断能量代价 $O(\rho)$，上述函数在 $\dot H^1$ 稠密。故在[实联络行列式 (1)](../gauge/determinant.md#公式)中，$L_b,Q_b$ 的变换均由同一个酉共轭实施。用 $\phi=(-\Delta)^{-1/2}v$ 作等距坐标，将上式按 $u$ 展开到一、二阶即可。因此 $\det_4$ 和各次高阶迹均不变，还须单独核对二阶项。

令 $w=\operatorname{curl} b$。有
$$
          \|P_T b\|_{\dot H^{1/2}}^2
                =\int\frac{w(x)\cdot w(y)}{2\pi^2|x-y|^2}\,dx\,dy .
$$
反演下 $w$ 变为 $-\lambda^2 O w\circ\iota$。换元后被积式中的单位矩阵改成 $O(x)O(y)^{\mathsf T}$。记 $z=x-y$。直接代入 $2x\cdot y=|x|^2+|y|^2-|z|^2$ 给


$$
 \frac{(O(x)O(y)^{\mathsf T}-I)_{ij}}{|x-y|^2}
   =2\frac{x_i}{|x|^2}\,\partial_{y_j}\log |z|
     +2\frac{y_j}{|y|^2}\,\partial_{x_i}\log |z|
     -2\frac{x_i y_j}{|x|^2|y|^2}.
$$
与 $w_i(x)w_j(y)$ 求和配对全为零，因两份旋度无散，右端一阶导数局部可积。故二阶项不变，行列式特征泛函给出 $K_*$ 的共形律。

## 共同热场

把[热场的局部平方公式](quadratic.md#局部公式)中的测试 $b_{R,p}$ 全部换成 $\iota^* b_{R,p}$。在每个固定 $R$ 下，这些局部平方和任意一组已经拉回的流窗的联合律，与原来完全相同。现在确认新平方收敛到的是 $T_*(\lambda^2 a^2\circ\iota)$。

具体地，读数的系数为
$$
       m_p(x)e^{iR p\cdot\iota x},\qquad
        m_p(x)=\lambda(x) O(x)n(p)\,a(\iota x).
$$
在测试支撑内 $m_p\cdot\nabla (p\cdot\iota x)=0$，故转 Itô 时只多 $\tfrac12\operatorname{div}m_p$ 乘相位，所有时长的矩支配原样适用。不同回路项的二阶矩已由流的共形律保持。这里用的是[两个不同跳的配对](quadratic.md#不同回路的项)只依赖二阶核。单桥对角项是 $\int\lambda^2(X_s)a(\iota X_s)^2 ds$。


在[一条桥的余项](quadratic.md#一条桥)中反向积分。所有核都是
$$
    \int \sigma_0(p)\,c_p(x,y)\,
                     e^{iR p\cdot(\iota x-\iota y)}\,dp ,
$$
$\sigma_0$ 为该页的频球密度，$c_p$ 由两份振幅或其中一份的散度组成。转为反向 Itô 也无 $R$ 项，仍因横向性。这些核有统一上界且在 $x\ne y$ 趋零，由反演的单射性即可。其余半桥的等距、鞅界和时长两端估计在同一固定紧支内实施。故新平方的极限如称，极化得 (1)。对一般 $F$ 可用一个相似变换、一次反演及另一相似变换的分解，避极点条件正保证中间测试紧支。
