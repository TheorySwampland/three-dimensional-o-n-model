# 非负源的二次支撑与有限秩集体相互作用

取有限铁磁 XY 图。令 $X_i,Y_i$ 为圆自旋的两分量，$P(h)=\log\langle e^{h\cdot X}\rangle_0$，$m_h=\langle X\rangle_h$，$K_h=\langle YY^{\mathsf T}\rangle_h$。下文的结论对任意有限图成立。集体相互作用的近似误差只按所用测试数计算，但它本身未把一个真实平面的微观接线换成有限秩作用。

## 非负正交象限上的二次支撑

写
$$
 A(h)=P(h)-\tfrac12 h^{\mathsf T}m_h .
$$
对所有非负向量 $g,h$，不要求二者可比，有
$$
 \boxed{\quad P(g)\le A(h)+\tfrac12 g^{\mathsf T} K_h g .\quad} \tag{1}
$$
等价地，右端在 $h\ge0$ 上的下确界等于左侧，因 $h=g$ 时取等。

令 $b=g-h,\ h_t=h+t b$。由 $m_{h_t}=K_{h_t}h_t$ 以及[双场逐行反单调性](route/gram.md#定理)，
$$
 \frac{d}{dt}
 \left(P(h_t)-\tfrac12 h_t^{\mathsf T}K_h h_t\right)
 = h_t^{\mathsf T}(K_{h_t}-K_h)b\le0 .
$$
此处 $h_t+h\ge0$，故可对两个场的差 $tb$ 逐行使用所引恒等式，$t=0$ 再用连续性。这就证明 (1)。特别地 $A(h)\ge0$。实向量场 $w_i\in\mathbb R^2$ 不必彼此平行时，令 $g_i=|w_i|$，由非负角 Fourier 展开有
$$
 \log\left\langle e^{\sum_i w_i\cdot s_i}\right\rangle_0
 \le P(g)\le A(h)+\tfrac12 g^{\mathsf T}K_h g .                   \tag{2}
$$
这里的绝对值在标签合并之后取。若 $g_i\le h_i$，可另用[多端相位下界](../../embedding/phase.md)将最后二次型换成保留角度的 $w^*K_hw$。

## 给定一个正场的有限秩构造

任选 $r\ge1$ 个非零非负向量 $f_1,\ldots,f_r$ 和正数 $a_1,\ldots,a_r$，允许各向量的支撑相交。记
$$
 h=\sum_\ell a_\ell f_\ell,\quad
 S=h^{\mathsf T}m_h,\quad
 \lambda_\ell=\frac{a_\ell}{f_\ell^{\mathsf T}m_h},\quad
 U_\ell=\sum_i f_{\ell i}s_i,\qquad
 W=\frac12\sum_\ell\lambda_\ell |U_\ell|^2 .
$$
每个分母严格正，因为 $m_h=K_h h$，$K_h$ 逐元非负且对角严格正。指数 $W$ 给出层内非负有限秩耦合，**包含**对角常数。对任意 $0<\epsilon<1$ 有
$$
 \boxed{\quad
 A(h)-\frac{\epsilon S}{2(1-\epsilon)}
 \le\log\langle e^{(1-\epsilon)W}\rangle_0
 \le A(h)+r\log(1/\epsilon).
 \quad}                                                          \tag{3}
$$
尤其取 $\epsilon=r/(r+S)$，得到下侧损失 $r/2$ 和上侧损失 $r\log(1+S/r)$。这对弱场、稀疏场也成立，不需要对磁化作额外下界。

**证明。** 写 $F$ 为列向量 $f_\ell$ 组成的矩阵，$\Lambda=\operatorname{diag}(\lambda_\ell)$。实对称正矩阵
$$
 B=\Lambda^{1/2}F^{\mathsf T}K_h F\Lambda^{1/2}
$$
逐项非负，并有严格正向量 $b=\Lambda^{-1/2}a$ 满足 $Bb=b$。故 $0\preceq B\preceq I$，例如用 $b$ 对角相似变换成随机矩阵。又 $|b|^2=S$。

取独立标准二维高斯 $G_\ell$。Hubbard–Stratonovich 恒等式给
$$
 \langle e^{(1-\epsilon) W}\rangle_0
 =\mathbb E_G
 \left\langle e^{\sqrt{1-\epsilon}\sum_\ell
                   \sqrt{\lambda_\ell} G_\ell\cdot U_\ell}\right\rangle_0 .
$$
内场各点模长至多为
$\sqrt{1-\epsilon}\,(F\Lambda^{1/2}|G|)_i$，$|G|$ 表示各二维向量的模组成的 $r$ 维向量。由 (2) 和 $K_h$ 逐元非负，内期望至多
$\exp(A(h)+(1-\epsilon)|G|^{\mathsf T}B|G|/2)$。再用 $B\preceq I$ 并积分高斯，得上界。下界甚至不用高斯积分。逐项完成平方给 $(1-\epsilon)W\ge h\cdot X-S/[2(1-\epsilon)]$，故得证。

## 不作正则化时的代价

令 $D=\sum_\ell\lambda_\ell\|f_\ell\|_1^2$。由 $W\le D/2$ 及 (3)，取 $\epsilon=r/(r+D)$ 并将下侧参数送至零，有
$$
 A(h)\le \log\langle e^W\rangle_0
 \le A(h)+\tfrac r2+r\log(1+D/r).                                  \tag{4}
$$
若每个 $f_\ell^{\mathsf T}m_h\ge c\|f_\ell\|_1$，则 $D\le S/c^2$。没有此下界时，一般不能直接对 (4) 用 $S$ 替换 $D$。例如许多独立圆自旋配以很弱的齐次场，二次作用可逼近平均场的临界系数，即使 $S$ 一直有界也会出现增长的归一常数。

## 与中性压强差的关系

将 $h$ 分为 $u,v$ 两组，并分别对 $u,v,u+v$ 应用 (3)。沿用各自场的正则化耦合，三次集体增压之差以误差
$O(\sum_\sigma r_\sigma[1+\log(1+S_\sigma/r_\sigma)])$
给出
$$
 A(u+v)-A(u)-A(v)
 =P(u+v)-P(u)-P(v)
 -\tfrac12\left[
 u^{\mathsf T}(m_{u+v}-m_u)+v^{\mathsf T}(m_{u+v}-m_v)
 \right].
$$
强度有固定下界的实际端面场也可使用 (4)。对固定长度、面积趋于无穷的平板，若每组用一个测试，上述误差除以面积趋零。三个集体增压使用的 $\lambda_\ell$ 依赖各自的磁化，不能把它们当作同一耦合。中性压强差还含有显示写出的两项响应，且尚未估计三个集体增压之差的大小。

## 对三项使用相同集体耦合

可以消去最后的显式响应项。令原图的混合增压为
$$
 D(u,v)=P(u+v)-P(u)-P(v).
$$
将测试分成不交的两组指标 $I,J$，场分别为
$u=\sum_{i\in I}a_i f_i$、$v=\sum_{i\in J}a_i f_i$。对任意正耦合参数 $\mu_i$，记
$$
 B_\mu(L)=\log\Big\langle
 \exp\big(\tfrac12\sum_{i\in L}\mu_i|U_i|^2\big)\Big\rangle_0,\quad
 D_\mu=B_\mu(I\cup J)-B_\mu(I)-B_\mu(J).
$$
注意同一 $D_\mu$ 内的每组参数在两处完全相同，因此对角项严格消去。$\mu_i$ 的增加使 $D_\mu$ 不减，这是对两组边耦合用 Ginibre 第二不等式。

分别令
$$
 \lambda_i^{\rm joint}=\frac{a_i}{f_i^{\mathsf T}m_{u+v}},
 \qquad
 \lambda_i^{\rm sep}=
 \begin{cases}
 a_i/(f_i^{\mathsf T}m_u),&i\in I,\\
 a_i/(f_i^{\mathsf T}m_v),&i\in J .
 \end{cases}
$$
写 $r=|I|+|J|$，$S=(u+v)^{\mathsf T}m_{u+v}$。则对 $0<\epsilon<1$，
$$
 \boxed{\quad
 D_{(1-\epsilon)\lambda^{\rm joint}}-E
 \le D(u,v)
 \le D_{(1-\epsilon)\lambda^{\rm sep}}+E,\qquad
 E=r\log(1/\epsilon)+\frac{\epsilon S}{2(1-\epsilon)} .
 \quad}                                                         \tag{5}
$$
右界中 $S$ 还可换成 $u^{\mathsf T}m_u+v^{\mathsf T}m_v$。

证明对每个 $L$ 写 $h_L=\sum_{i\in L}a_i f_i$。任何 $\lambda>0$ 下都有
$$
 B_{(1-\epsilon)\lambda}(L)
 \ge P(h_L)-\frac1{2(1-\epsilon)}\sum_{i\in L}\frac{a_i^2}{\lambda_i}
$$
由完成平方。若 $\lambda_i=a_i/(f_i^{\mathsf T}m_{h_L})$，由 (3) 还有
$$
 B_{(1-\epsilon)\lambda}(L)
 \le P(h_L)-\frac12\sum_{i\in L}\frac{a_i^2}{\lambda_i}
       +|L|\log(1/\epsilon).
$$
为得 (5) 右侧，对联合项用前式，两单独项用后式，取 $\lambda=\lambda^{\rm sep}$。为得左侧，交换使用次序并取 $\lambda=\lambda^{\rm joint}$。分别相减即得。端场及联合场皆非负，故 $\lambda^{\rm joint}\le\lambda^{\rm sep}$。

对平板每端用单一平面测试，$r=2$。取 $\epsilon=2/(2+S)$，则总误差至多 $1+2\log(1+S/2)$，固定端场强度下除以面积趋零。也可对未正则化耦合用 (4)，总误差除以面积仍趋零。界的上侧只需估计零场中两组非负集体边之间的混合增压。尚未证明实际临界平板上它相对旋转刚度足够小。
