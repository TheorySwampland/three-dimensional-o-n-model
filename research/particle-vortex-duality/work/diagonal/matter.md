# 整数物质流与磁通流的精确源变换

**研究推导，待复核。** 在 [GG 的闭 Villain 模型](../gauge/source.md#参数和测试)中，标量跳跃有自己的整数 Fourier 流，区别于实面通量。记 $Y=J/c_e$ 为动能归一化场强的 Hodge 对偶，$J=*F_a/(2\pi)$、$c_e=e/(2\pi)$。在给定的共同反项下，每个曲率连续聚点都确定一份整数物质流的标度极限 $K$，无需再抽子列。下面给整份源变换和它的反射空间。它不要求先有[谱总质量等式](maxwell.md)。

## 有限格与极限

对每个有限环面令 $I$ 为[正整数键流表示](variation.md#正整数流表示)中的标量跳跃流，散度零，三个绕数为零。这里“正”指其概率权，$I_b$ 本身取有符号整数。对任意实键表 $u$，

$$
 \boxed{\quad
     \mathbb E_{\rm loop} e^{i(I,u)}
      =e^{-\|du/e_f\|^2/2}
          \mathbb E_{\rm fine}\exp\langle\mathfrak f,du/e_f\rangle .
          \quad}                                                     \tag{1}
$$

在角展开前，左端等于把跳跃中的单位电荷角 $b$ 改成 $b+u$ 后的配分比。在分子以这个新角作变量，跨主支时用整数余边界改写闭面表。因此原 Maxwell 高斯的自变量变为 $\mathfrak f-du/e_f$，完成平方即得。闭整数的全部周期仍在求和。实 $u$ 乘任意复数时两侧皆整，有限体积中绝对值上界只需四次势吸收任意固定系数的 $\sum \rho_x\rho_y$。故有
$$
                  \mathbb E_{\rm loop} e^{(I,u)}
                             \le e^{\|du/e_f\|^2/2} .                \tag{2}
$$

取 $a$ 为紧支光滑实向量测试，$u_b=\int_b a$ 用物理边长 $\epsilon$ 的有向线积分，$K_{N,n}(a)=(I,u)$。于是 $du$ 是面上的旋度通量，
$$
          (du/e_f)_p
        =\epsilon^{3/2}(*\operatorname{curl}a)_{\mu\nu}(y_p)/e
                           +O_a(\epsilon^{7/2}) .
$$
误差在 $\ell^2$ 趋零。由[曲率源界和极限顺序](../gauge/source.md#极限和全阶界)，固定层时任何有限面源都可按面心插值，在该层先取热力学极限。再取连续极限，(1)–(2) 给共同的有限维律与全部固定阶矩收敛，并有
$$
 \boxed{\quad
  \mathbb E e^{i K(a)}
       =\exp(-\|\operatorname{curl}a\|_2^2/(2e^2))
                   \mathbb E e^{Y(\operatorname{curl}a/e)},\qquad
  \mathbb E e^{K(a)}\le\exp(\|\operatorname{curl}a\|_2^2/(2e^2)).
 \quad}                                                             \tag{3}
$$
(3) 由正定性及 Schwartz 连续性给实随机分布。它逐样本守恒，全部源矩及平移、旋转变换按 (3) 得出，允许重叠测试。有限格的两个期望用不同积分，公式只确定两份律，没有指定同时抽取 $K,Y$ 的正联合概率。

## 横向场

在 $f=\operatorname{curl}a/e$ 上定义 $R(f)=K(a)$。由 (3) 这是良定义的 $L^2$ 连续映射，连续性对任意固定阶随机矩都成立。上述旋度在横向 $L^2$ 稠密，因为与它们正交的横向向量在分布意义上同时散度零和旋度零，在 $L^2$ 只能为零。其余方向按 $R(f)=R(P_T f)$ 定义。于是
$$
\begin{aligned}
 \mathbb E e^{i R(f)}
       &=e^{-\|P_T f\|_2^2/2}\mathbb E e^{Y(f)},\\
 \mathbb E e^{i Y(f)}
       &=e^{-\|P_T f\|_2^2/2}\mathbb E e^{R(f)},\\
 \mathbb E R(f)^2+\mathbb E Y(f)^2&=\|P_T f\|_2^2 .
\end{aligned}                                                        \tag{4}
$$
两者均为参数一的横向次高斯场。第二式由第一式整延拓并用反号对称。这一正概率的互补关系比只看方差强。例如一族测试 $f$ 上的高斯方差亏损一致趋零时，$\mathbb E e^{iY(f)}$ 与相应高斯特征函数的差也一致趋零，只需 $\|P_T f\|$ 有界。因 $R(f)$ 的二阶矩就是这个亏损，而且 $\mathbb E e^{2R(f)}$ 一致有界。

## 物质流谱与接触项

写 $d\bar\nu=d\nu/c_e^2$，其中 $\nu$ 来自[磁通谱](spectrum.md#谱测度)。以 $C_K$ 表示 $K$ 的协方差乘子，有
$$
 \begin{aligned}
 C_K(p)
    &=\frac{|p|^2 I-pp^{\mathsf T}}{e^2}
        \left(1-\int\frac{|p|^2}{|p|^2+M^2}\,d\bar\nu(M)\right)\\
    &=\frac{|p|^2 I-pp^{\mathsf T}}{e^2}
        \left(1-\|\bar\nu\|
                 +\int\frac{M^2}{|p|^2+M^2}\,d\bar\nu(M)\right).
 \end{aligned}                                                       \tag{5}
$$
第一式的 $1$ 是跳跃源响应中必要的接触项。第二式的 $1-\|\bar\nu\|$ 在[短距归一化](maxwell.md)下为零。因此正质量谱为 $M^2\,d\bar\nu(M)/e^2$，不预设其总质量有限。低动量二次系数精确为 $1/e^2$。对次数 $2k\ge4$ 的联合累积量，(3) 给
$$
   \operatorname{cum}_{2k} K(a_j)
      =(-1)^k e^{-2k}\operatorname{cum}_{2k}Y(\operatorname{curl}a_j).
$$
在分离位置，二次的局域项也消失。尤其[磁通的四阶正性](../gauge/duplicate.md)给旋度非零的测试严格正的物质流四阶截断量。这里 $K$ 读的是带源接触处方的 Fourier 流，和直接读实跳跃正弦有虚单位及同键修正的区别。

## 同一个单流反射空间

对 $K$ 的反线性反射，取整数 Fourier 流所需的轴向量作用 $\vartheta a=-S a(S\,\cdot)$，$S$ 是时间反射矩阵。$Y$ 也用此作用，故
$\operatorname{curl}\vartheta a=-\vartheta\operatorname{curl}a$。由 (3)，在反射商上
$$
     [e^{iK(a)}]\ \longmapsto\
       e^{-\|\operatorname{curl}a\|^2/(2e^2)}
                         [e^{Y(\operatorname{curl}a/e)}]            \tag{6}
$$
保持 Gram 内积。确实正负侧的旋度测试支撑互离，使高斯对角因子相乘，负侧字符共轭之负号抵消上述旋度负号。右端实指数由次高斯性属于正半空间的普通 $L^2$，故 (6) 证明 $K$ 的反射正性。此等距嵌入保持常向量及正时间、空间平移，于是 $K$ 也有中心化隙 $M_0$。字符差商给单流映射
$$
                [K(a)]\longmapsto -i[Y(\operatorname{curl}a/e)] .
$$

在闭单流子空间上此映射满射。证明如下。若 $v$ 与右端所有单流向量正交，则也与每个 $[Y(\Delta f)]$ 正交，$f$ 是正时间紧支光滑测试。这由 $\Delta f=\nabla\operatorname{div} f-\operatorname{curl}\operatorname{curl} f$ 及守恒得到。由[单流谱的时间反演](spectrum.md#谱测度)，单流向量的能量、二维空间动量联合谱在 $E^2-|q|^2\ge M_0^2$。对 $\Delta f$ 再作任意正时间和空间平移，所得配对为
$$
       \int e^{-sE+i x\cdot q}(E^2-|q|^2)
                          \,d(v,\Pi(E,q)[Y(f)])=0 .
$$
$\Pi$ 为上述联合谱投影，测试与正时间边界之间有余隙，求导也可由测试差商直接实现。Laplace 和 Fourier 唯一性使带因子的复测度为零。因因子有严格正下界，$v$ 与所有 $[Y(f)]$ 正交。这证明满射及两种单流态共同的谱底，未断言两份完整的多项式反射空间相等。
