# 只用二阶矩把高斯亲和度传给似然

**研究推导，待复核。** 这是[正似然刚性](rigidity.md)的序列版本。去掉对数凸性下界和所有高阶导数假设，允许似然沿原列偶尔极小。目标是由角动量的中心极限得到真实角得分的中心极限。

## 结论

设 $L_n$ 为实轴上的正连续平方根似然，逐个满足[平移恒等式 (1)](rigidity.md)，$L_n(0)=1$。假定在原点二次均值可微，$Z_n=L_n'(0)$，且对某个 $\sigma>0$，
$$
      c_n(t)=\mathbb E L_n(t)\longrightarrow e^{-\sigma^2t^2/2}
              \quad (t\in\mathbb R),\qquad
                  \mathbb E Z_n^2\longrightarrow\sigma^2.
$$
则
$$
 \boxed{\qquad
    (L_n,Z_n)\Longrightarrow (e^{t Z-\sigma^2t^2},Z),\qquad
      Z\sim N(0,\sigma^2),
     \qquad}                                                        \tag{1}
$$
函数取紧集上一致收敛拓扑。特别在每个固定紧区间 $\log L_n(t)=tZ_n-\sigma^2t^2+o_{\Pr}(1)$。任意固定 $t$ 的 $L_n(t)^2$ 一致可积。若在多个参数中沿每一方向满足同一组假设，零方差方向也允许，则得联合得分的高斯极限，展开在每个固定方向的紧区间内成立，可同时保留有限多条方向。这里不要求多参数紧集上的统一余项。

## 用整条轨道的局部平均换测度

由平移恒等式，
$$
       \mathbb E L_n(s)L_n(t)=c_n(t-s),\qquad
       \mathbb E L_n(t)^2=1 .
$$
在原点的二次均值可微性因此传到每个点，导数二阶矩相同。等价地，用连续正定函数 $c_n$ 的概率谱，二阶矩为 $\mathbb E Z_n^2$。差商的二阶矩和 Fatou 给谱二阶矩有限，再用支配收敛得到等号。因而样本在局部有平方可积的弱导数，且任一有限区间上期望的导数平方积分是区间长度乘 $\mathbb E Z_n^2$。

取 $p(t)=e^{-|t|}/2$，令
$$
         D_s(f)^2=\int p(u) f(s+u)^2du,\quad
         d\nu_n=D_0(L_n)^2 d\Pr,\qquad A_n=L_n/D_0(L_n) .
$$
这是概率律，$D_0(A_n)=1$。在 $\nu_n$ 下，$A_n$ 的二点矩仍是 $c_n(t-s)$，任意紧区间上的弱导数有同一积分界。故 $A_n$ 在局部连续拓扑紧。任意固定紧区间，$A_n$ 的平方积分有确定上界，因而由一维不等式
$$
      \|f\|_\infty^2\le C_I\|f\|_2^2+2\|f\|_2\|f'\|_2
$$
可知 $\sup_I|A_n|^4$ 的期望有统一上界。于是任一极限 $A$ 非负连续且
$$
         \mathbb E_\nu A(t) A(s)=e^{-\sigma^2(t-s)^2/2}.
$$
加权平方积分的尾部期望是 $p$ 的尾积分，故 $D_0(A)=1$ 几乎必然。

设 $S_s f=f(s+\cdot)/D_s(f)$。重新定标后的换元式为
$$
          \mathbb E_\nu D_s(A)^2 F(S_s A)=\mathbb E_\nu F(A).         \tag{2}
$$
这在有限 $n$ 由直接代入原式得到。对每个固定 $s$，$D_s(A_n)^2$ 在 $e^{-|s|},e^{|s|}$ 之间，且可由紧区间截断一致地按均值逼近。故对有界连续 $F$ 可以取极限，再延伸到非负 Borel 函数。

## 松弛后的轨道仍是高斯

几乎必然 $A$ 在全实轴上属于 $L^1\cap L^2$。事实上由二点矩，任意固定 $K<\infty$ 和 $0<\delta<\sigma^2/2$ 有
$$
     \mathbb E_\nu\Big(\int_{-K}^K A(s)ds
               \int_{\mathbb R} e^{\delta t^2}A(t)dt\Big)<\infty .
$$
因 $D_0(A)=1$，取足够大的整数 $K$，知每条轨道有上述加权可积性。又 $\int p(t)|A'(t)|^2dt$ 期望有界，由局部弱导数范数下半连续得到。在各单位区间用前面的不等式，$A(t)\le C(A)e^{|t|/2}$，得平方可积。

令 $B(f)=\int f(x)^2dx$。在 (2) 取
$$
        F(f)= f(0)f(t)\,
                 \frac{\int p(x+s) f(x)^2dx}{B(f)} .
$$
左侧为 $\mathbb E_\nu[A(s)A(s+t)/B(A)]$。对 $s$ 积分，得到
$$
      \mathbb E_\nu \frac{\int A(s)A(s+t)ds}{B(A)}
                        = e^{-\sigma^2 t^2/2}.
$$
[双侧正性和单轨道证明](rigidity.md#正函数与正-fourier-变换)只用非负连续、可积和平方可积，故 $A(t)=A(0)e^{tZ-\sigma^2t^2}$，特别 $A(0)>0$。

回到原测度须用 $A_n(0)^2$ 加权再将函数除以 $A_n(0)$。由上面的四阶矩，这一步在极限成立。故 $L_n$ 的任何极限都具有形式 $e^{tZ-\sigma^2 t^2}$。再用 $\mathbb E L_n(t)^2=1$ 传递一阶平均，知 $Z\sim N(0,\sigma^2)$。该极限的二阶矩仍为一，得平方一致可积。

## 带上原点得分

$c_n$ 的概率谱弱趋于方差 $\sigma^2$ 的中心高斯，且二阶矩收敛。故 $Z_n$ 与 $(L_n(t)-1)/t$ 的均方差按先 $n\to\infty$ 再 $t\to0$ 的次序趋零，因为该差为
$$
        \int\left|\mathrm i x-\frac{e^{\mathrm i tx}-1}{t}\right|^2
                  d\widehat c_n(x),
$$
这里 $\widehat c_n$ 表概率谱。由此得 (1)。零方差方向用导数均方趋零直接处理。多参数时，一维投影给得分联合极限，再利用每条固定线上已知趋零的展开余项。
