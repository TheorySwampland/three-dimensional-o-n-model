# 维三标量四点有限部的径向谱与自旋二接触项

**R41，基场计算，研究推导待复核。** 对单一实共形聚点，设有有限能带、[偶层下界](../stress/fusion.md#只假定共形子列时)、[截能自旋界](../stress/radial.md#截能生成元)及[有限能态的分离配对](../isolation/band.md#带任意精度的准备)。取实标量初级态 $A\in\mathcal E_3$，其中 $\mathcal E_3$ 为能量三的内部带符号置换与空间立方群不变部分，假设
$$
                  \mathcal C_0(A,A,W)=0\qquad(W\in\mathcal E_3).
$$
这包括 [R40](fourth.md) 中每条实形式弧的首方向。下面计算该文的 $\mathcal I(A)$，不需要另给形式弧。

## 两个公式

固定单位向量 $e$，无穷远按单位球反演归一。写
$$
     G(z)=\langle A(0)A(e)A(\infty)A(z)\rangle,\qquad
     G(r\omega)=\sum_{\lambda,l} c_{\lambda,l}\,
                       r^{\lambda-6}P_l(e\cdot\omega)
                                     \quad(0<r<1).                  \tag{1}
$$
$P_l$ 为 $P_l(1)=1$ 的 Legendre 多项式，$\lambda$ 为整份径向能量，含后裔。$c_{\lambda,l}\ge0$，且 $c_{3,0}=0$。第一个公式只用自旋零的全部谱及能量三的自旋二项，
$$
 \boxed{\quad
  \frac{\mathcal I(A)}{8\pi}
       =\operatorname{fp}_{\epsilon\downarrow0}
            \sum_{\lambda\ne3}
              \frac{c_{\lambda,0}}{\lambda-3}
                            e^{-\epsilon(\lambda-3)}
                           -\frac{c_{3,2}}6 . \quad}               \tag{2}
$$
有限部先对固定 $\epsilon>0$ 求和，再取 $\epsilon\downarrow0$ 展开的常数项。此处不预设自旋二只有一份真应力。若 $A$ 是 R40 的首方向，谱和的常数项必须恰为 $c_{3,2}/6$。

另一公式保留一块互离紧区。取 $0<a<1/2$，令
$$
          D_a=\{z:a\le |z|\le 1/a,\quad |z-e|\ge a\}.
$$
则
$$
          \mathcal I(A)=\int_{D_a}G(z)\,dz
               +12\pi\sum_{\lambda\ne3}
                         \frac{c_{\lambda,0}}{\lambda-3}a^{\lambda-3}.
                                                                    \tag{3}
$$
对任意 $L>3$、$a<a'<1$，第二项中 $\lambda>L$ 的和非负且至多为
$$
         \frac{12\pi}{a^3(L-3)}(a/a')^L\,
                       (a')^6\fint_{S^2}G(a'\omega)\,d\omega .      \tag{4}
$$
因此可用有限标量谱、一处球平均及一个紧区积分排除取等，不必给整份谱的增长率。

## 球面展开

对 $0<t<1$，在单位球径向空间中取 $V_t(n)=t^6[A(0)A(tn)]$。由[分离有限能乘积的强准备](../isolation/band.md#带任意精度的准备)成立，且 $V_{ut}=u^D V_t$，$0<u<1$。用球面反演再将 $e/t$ 缩到 $e$，
$$
                   (V_t(e),V_t(n))=t^{12}G(t^2 n).
$$
分能量及转动自旋，$V_t(e)$ 在绕 $e$ 的旋转下不变，各个自旋 $l$ 上的矩阵系数即 $P_l(e\cdot n)$ 乘该分量的范数平方。故 (1) 中
$$
              c_{\lambda,l}=t^{-2\lambda}
                         \|\Pi_{\lambda,l}V_t(e)\|^2
$$
不依赖 $t$。取 $n=e$ 即得任意 $r<1$ 的绝对可和及小半径处一致的截断幂次余项。

由内部反转对称及[偶层下界](../stress/fusion.md#只假定共形子列时)，除真空外 $\lambda\ge2\Delta>1$。自旋 $l\ge1$ 时 $\lambda\ge l+1$，因为初级满足此界，从非真空偶标量起的后裔能量更大。能量三的零自旋部分通过内部投影和方向平均，只读 $\mathcal E_3$，其元素均为[标量初级](../isolation/resonance.md#维数三的对称子空间)。故 $c_{3,0}=0$。

还要用 $c_{2,1}=0$。交换 $0$ 与 $r\omega$ 的标签，平移后把 $e-r\omega$ 旋转和缩放到 $e$，令 $a_r=|e-r\omega|$、$R_r(e-r\omega)=a_r e$，$R_r\to1$，则
$$
                G(r\omega)=a_r^{-6}G(-rR_r\omega/a_r).
$$
真空项完全相同。$1<\lambda<2$ 的项只有标量，左右之差为 $O(r^{\lambda-5})=o(r^{-4})$。能量二的自旋一项首系数则变号，故为零。能量三允许自旋一、二，下面只有自旋二给常数修正。

## 三个球形小孔

以正三角形的第三点为反演中心，半径取一，再平移旋转，把三个外点送到 $0,e,\infty$。三枚外腿的局部倍率在各自图内全为一；积分变量 $z$ 的量纲三恰与体积元相消。于是 $\mathcal I(A)$ 为 $G(z)$ 在这三处取球形有限部的积分，无穷远用单位反演图。说明切口的改变。在 $0$ 处有 (1)，在 $e$ 处以 $e-z$ 作变量同样成立，因为 $G(e-z)=G(z)$。反演下 $G(z)\,dz$ 不变，故无穷远也相同。

变换后的光滑孔在各自图内可写为 $\chi(|y|g(y)/\delta)$，$g$ 光滑且 $g(0)>0$。与 $g$ 固定在零点的值相比，差支在 $|y|\asymp\delta$。令 $y=\delta w$，展开到三阶。第 $j$ 阶系数在 $w\mapsto-w$ 下有奇偶性 $(-1)^j$，与能量 $\lambda$ 项合并付 $\delta^{\lambda-3+j}$。产生常数只可能有 $\lambda=0,j=3$ 或 $\lambda=2,j=1$。对应项都是标量，角积分为零。由 $c_{3,0}=0$，径向孔的倍率和过渡形状也不影响常数，故可直接用半径 $\delta$ 的硬球孔。相应展开对连续 $\delta\downarrow0$ 成立，[R40](fourth.md) 的几何序列上取同一常数。

将三孔各自扩大到 $a$，每个环的有限部都是
$$
                  4\pi\sum_{\lambda\ne3}
                        \frac{c_{\lambda,0}}{\lambda-3}a^{\lambda-3}.
$$
高于三的项由正性和 $a<1$ 直接积分求和。余下区域是 $D_a$，得 (3)。在 (1) 上取半径 $a'$ 的球平均即得 (4)。

## 切去经过第三点的一片薄层

在 $0,\infty$ 仍各取球形有限部，但把 $e$ 处球孔换成整片 $|\log|z||\le\epsilon$。保留区反演对称，故这时的积分是
$$
       2\operatorname{fp}_{\delta\downarrow0}
                \int_{\delta<|z|<e^{-\epsilon}} G(z)\,dz
           =8\pi\sum_{\lambda\ne3}
                    \frac{c_{\lambda,0}}{\lambda-3}e^{-\epsilon(\lambda-3)} .
                                                                    \tag{5}
$$
只须在固定球 $|e-z|<a$ 内计算两种截法的差。球外略去的薄层积分趋零。球内能量大于三的余项可积，可直接取极限。

令 $e-z=r\omega$、$v=e\cdot\omega$，
$$
    r_+=1-e^{-\epsilon},\qquad r_-=e^\epsilon-1,\qquad
    A_l(v)=\int_v^1 P_l(w)\,dw,\qquad
    b_\sigma(r)=\frac{\sigma r}2+
                         \frac{(2-\sigma r_\sigma)r_\sigma}{2r}
                       \quad(\sigma=\pm1).
$$
条件 $|e-r\omega|<e^{-\epsilon}$ 等价于 $v>b_+(r)$，而 $|e-r\omega|>e^\epsilon$ 等价于 $-v>b_-(r)$。在 $0<r<a$ 时相应帽非空恰为 $r>r_\sigma$。对 (1) 中一项，去薄层后的积分除去 $c_{\lambda,l}$ 为
$$
       2\pi\sum_{\sigma=\pm1}\sigma^l
                 \int_{r_\sigma}^a r^{\lambda-4}A_l(b_\sigma(r))\,dr .
                                                                    \tag{6}
$$

### 低于三的通道

若 $\lambda<3$ 非整数，展开 $A_l$ 这个多项式后逐项积分。下限只产生 $\lambda$ 加整数次幂的项，因而无常数。上限的常数即令 $r_\sigma=0$，两边相加用
$$
                  A_l(v)+(-1)^l A_l(-v)=2\mathbf1_{\{l=0\}} .
$$
所以与球孔的有限部相同。

整数 $\lambda<3$ 只剩 $0,2$ 的标量。此时 $A_0(b)=1-b$。上限的常数同前，若 $\lambda=2$，线性项 $\sigma r/2$ 给的上限对数也相消。下限除可能的 $\log r_+-\log r_-$ 外，只有
$$
           r_+^{\lambda-3}+r_-^{\lambda-3},\qquad
           r_+^{\lambda-2}-r_-^{\lambda-2}
$$
的常数倍。因 $r_+(-\epsilon)=-r_-(\epsilon)$，这两式都是关于 $\epsilon$ 的奇 Laurent 级数，常数为零。对数差趋零。故这些项也没有修正。

### 能量三的有限修正

这里只剩 $l=1,2$。在 (6) 中减去把 $b_\sigma(r)$ 换为 $\sigma r/2$ 的项。所减两项在共同积分区间相消，剩余的下限差至多为 $C|\log(r_+/r_-)|=o(1)$。差项中令 $r=r_\sigma y$，则
$$
        b_\sigma(r)=\frac1y+
                    \frac{\sigma r_\sigma}2(y-1/y).
$$
差项被 $C\,dy/y^2$ 支配，因为改变量 $b_\sigma(r)-\sigma r/2$ 至多为 $C/y$。故 (6) 趋向
$$
        2\pi(1+(-1)^l)\int_0^1\frac{A_l(v)-A_l(0)}{v}\,dv .
$$
对自旋一该值为零。对自旋二，$A_2(v)=(v-v^3)/2$，所得为 $4\pi/3$。这两种球孔积分均为零，故 (5) 的常数项比 $\mathcal I(A)$ 多 $4\pi c_{3,2}/3$，得到 (2)。

这项来自球孔与整片薄层的几何差。在 (5) 先作角平均时，能量三的自旋二恰被平均到零，但不能因此在 (2) 中删去它。公式没有给正规化谱和的符号；逐系数非负也不能直接判定取常数项后的正负。
