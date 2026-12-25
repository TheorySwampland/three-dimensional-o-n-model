# 单源的相切楔形只需一条推进轨道

**研究推导，待复核。** 在[格点压缩](compression.md)中，用 $j:\mathcal H_1\to\mathcal K$ 记一次磁空间的等距嵌入，$E_C\subset\mathcal K$ 记切分所给的闭实空间。设 $E=E_1(W)$ 为一开楔形中的实一次空间，$(J,\Delta)$ 为它的极分解数据，$V(s)=\Delta^{-is/(2\pi)}$。取实紧支光滑磁源 $\xi\in E$。假设
$$
                    jV(s)J\xi\in E_C^\angle
                         \qquad(s\in\mathbb R).                     \tag{1}
$$
则对所有 $u>0$，
$$
   \langle j\xi,R_{E_C}(u)j\xi\rangle
             \le\langle\xi,(u+\Delta)^{-1}\xi\rangle .               \tag{2}
$$
故在 $j\xi\in E_C$ 时，压缩模读数有限并有楔形上界。即使不知道 $E_C$ 中其它向量压回一次空间后是否在 $E$ 中也成立。

## 轨道生成的实空间

在 $\mathcal H_1$ 取 $\xi$ 关于 $V$ 的复循环空间 $H_\xi$。它约化 $\Delta$。由 $J\xi=\Delta^{1/2}\xi$ 及 $J V(s)=V(s)J$，$J$ 也保持 $H_\xi$。而 $J\xi$ 仍对 $V$ 在 $H_\xi$ 中循环，因乘子的谱函数 $\lambda^{1/2}$ 几乎处处不为零。故 $E_\xi=E\cap H_\xi$ 是标准实空间，模数据就是限制。其辛补在 $H_\xi$ 内取，有
$$
         E_\xi^\angle=
              \overline{\operatorname{span}_{\mathbb R}
                             \{V(s)J\xi:s\in\mathbb R\}} .            \tag{3}
$$
事实上右侧向量均由辛补的 Tomita 算子 $J\Delta^{-1/2}$ 固定。它们的复包是该算子的图核心。在 $\eta=J\xi$ 的循环谱表示中，图范数对应有限测度 $(1+\lambda^{-1})d\mu_\eta(\lambda)$。对数变量的全部指数在此测度下稠密，直接用 Fourier 唯一性。对图逼近取实部，即对 $h$ 作 $(h+J\Delta^{-1/2}h)/2$，得 (3)。

由 (1)–(3)，$E_C$ 投到 $jH_\xi$ 后包含于 $jE_\xi$。对[图的两槽](mean.md#两层正差)一起投影，源项不动，两个负平方项只增不减。优化得 (2)。若 $j\xi\in E_C$，则另一端的对数矩由图对 $(j\xi,j\xi)$ 控制，积分得到
$$
                  k_C[\xi]\le k_E(\xi).
$$
本论证只要求一份正能标量二点，不要求幂律。轨道参数也可限于任一可数稠密集。

## 几何范围

用[相切楔形](angle.md)的光坐标 $v=t+n\cdot x,\ w=t-n\cdot x$，$W=\{v>-a,\ w<Y\}$。按 [Bisognano–Wichmann 楔形定理](https://arxiv.org/abs/0812.1511)，对中性实分量 $J$ 同时反射 $v+a,w-Y$，推进分别乘 $e^s,e^{-s}$。故 (1) 只需在 $W'$ 中实现一族真实磁窗，其横向投影始终与原窗相同。若原窗位于 $|t|+|x|<R$，整族位置满足
$$
       n\cdot x<-\frac{a+Y}{2},\qquad
                    |x-(n\cdot x)n|<R .
$$
更精确地，若源点为 $(v_0,w_0,x_{\perp,0})$，则轨道点为
$$
       v=-a-e^s(v_0+a),\qquad w=Y+e^{-s}(Y-w_0),
              \qquad x_\perp=x_{\perp,0}.
$$
横向投影窄并不保证将整族搬到某一固定时间平面后仍窄。特别地，若在平面上留下贯穿的直缝，除非缝向平行于楔边，所需全部轨道点未必与缝类空分离。因而上述缩小不能直接从[两缝传播](slit.md)取到各角度共同的上界。
