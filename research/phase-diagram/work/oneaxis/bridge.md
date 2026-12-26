# 翻转左端场后，右端预测在层间直段上的梯度

**研究推导，待复核。** 三维最近邻球面模型，$N\ge5$，$m_*(\beta)=0$。在[中段球面输运](../../../ising-to-o-n/work/infrared/hodge.md#两个不同平面的整体旋转)中，端场各自独有的实轴还可以用来测量有限翻转。只需普通柱，毋须中间场。下面的必要条件在[真实竖边插入的布朗桥](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)上读一根实坐标的导数。

取正交单位轴 $X,T,U,Y,Z$，亦用同一字母表示自旋在该轴的坐标。正方形自由截面的两边都与 $n$ 同阶，面积 $A\asymp n^2$，两原端面相距 $n$，外侧允许各接任意有限自由延伸。置 $D=A/n$。左、右两端场分别是
$$
       L(aX\pm bT),\qquad R(aX+bU),\qquad
                      a=b=1/\sqrt2 ,
$$
其中 $L,R$ 是支在各自原端上的非负系数。内段 $B$ 为从 $\lceil n/3\rceil$ 到 $\lfloor 2n/3\rfloor$ 的所有层。以 $+$ 图为原图，记
$$
       K_{ij}=\mathbb E[Y_iY_j],\quad u=K L,\quad
                         \Gamma=L^{\mathsf T} K R.
$$
用 $S_t$ 表示层间桥，时间按原层编号，桥的扩散系数 $1/\beta$。在 $B$ 内非整数 $t$，以 $Q_t(z)$ 表示右半柱给出
$$
                     \mathbb E[R\cdot T\mid S_t=z]
$$
的光滑版本。它不读左端场，故两图使用同一个函数。对任意固定方向的齐次正场体增压，使用[已有幂界](../sampling/sparse.md) $H(h)\le C h^{1+\alpha}$，置 $\theta=\alpha/(1+\alpha)$，例如取 $\alpha=3/61$，则 $\theta=3/64$。

## 实际桥上的耗散

在任一图中有
$$
 \begin{aligned}
      &\mathbb E_\pm Q_t(S_t)=\pm b\Gamma,\qquad
            \operatorname{Var}_\pm Q_t(S_t)\le C D,\\
      &\int_{\lceil n/3\rceil}^{\lfloor2n/3\rfloor}
                    \mathbb E_\pm|\nabla Q_t(S_t)|^2\,dt
                            \le C D .
 \end{aligned}                                                      \tag{1}
$$
$\Gamma\ge0$ 由给定其它坐标后的 $Y$ 符号图得到。用 $T,Y$ 面整体转动，$\mathbb E T_i=b u_i$，故均值式成立，换号不改变 $K$。又 $\Gamma\le C D$，可在 $X,Y$ 面使用[分离面角速度](../../../ising-to-o-n/work/infrared/hodge.md#两个不同平面的整体旋转)而不移动 $T,U$ 项。

说明这里为什么对带有非零均值的 $R\cdot T$ 仍有方差界。令 $\mathcal P(\xi,\eta)$ 为左右两组端场在 $T,U$ 平面分别转过 $\xi,\eta$ 的对数配分，$X$ 分量不动。它只依赖相对角。原点处
$$
 |\partial_\eta^2\mathcal P|
   =|\partial_\xi\partial_\eta\mathcal P|
   =b^2\big|\operatorname{Cov}(L\cdot U,R\cdot T)\big|
   \le b^2\Gamma
$$
由[余维二的协方差支配](../../../ising-to-o-n/work/ising-ii/lorentz.md#任意分量数的协方差支配)得到。取层函数 $f$ 在整个 $B$ 及其左方为零，在右端面及其右方为一，在二者间线性。把右端转角用变量代换移到边上，各键的角差为 $\pm\eta(f_i-f_j)$。记改变后的指数在零角的一阶导数为 $J$。二阶导数的绝对值至多 $\beta\sum_{ij}(f_i-f_j)^2\le CD$，每条无向键计一次。故
$$
          \operatorname{Var}J\le b^2\Gamma+CD,\qquad
                       \mathbb E[J\mid S_t]=\pm b Q_t(S_t).
$$
第二式的符号只取决于方向约定，因为代换不动切口及所在真实两层。于是得到 (1) 的方差界。再用[右预测的耗散恒等式 (2)](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)，在每步上方差导数是 $\beta^{-1}\mathbb E|\nabla Q_t|^2$，整个中段各步相接。由于均值沿柱不变，计费只须用方差，无需把均值平方计入。

## 中段磁化的幂

两端场不论多强，均有
$$
                  \sum_{i\in B} u_i\le C |B| n^{-\theta}.
                                                                    \tag{2}
$$
用 $\pi$ 表示平移不变零场参考态。柱在 $B$ 上的边缘 $\mu_B$ 满足 $D(\mu_B\Vert\pi_B)\le C n^2$。事实上分别给定 $B$ 以外自旋，柱和全格在 $B$ 内部的相互作用一样，只有 $O(n^2)$ 条穿边的作用有差异，且单边差异有界。两个核间密度比的同一上界可传给任意混合。按[逐点棋盘比较 (3)](../sampling/sparse.md#在指定位置加场)，
$$
       \log\pi e^{h\sum_{i\in B} T_i}\le C |B| h^{1+\alpha}.
$$
熵变分取 $h=n^{-1/(1+\alpha)}$，再用 $\mathbb E T_i=b u_i$ 即得 (2)。这里没有把有外场的柱视作平移不变图。

## 只动一个坐标的直段

按[单次翻转](../../../ising-to-o-n/work/continuity/mirror.md#单次翻转)耦合两图，只改变 $T$ 符号，写 $S_t^+,S_t^-$ 为耦合后使用相同桥噪声的两层，置
$$
       Z_t^v=(1-v)S_t^-+vS_t^+,\qquad 0\le v\le1 .
$$
在每个横向位置，差沿 $T$，其长度介于零与二之间，期望等于 $2b u_i$ 在两邻层的线性插值。故对 $B$ 内的任一非整数时间集合 $I$，有
$$
      \int_I\mathbb E |S_t^+-S_t^-|^2 dt
                  \le C |B| n^{-\theta}.
$$
将 (1) 的两均值相减，在直段上积分，用 Cauchy 得
$$
 \boxed{\quad
    \int_I\int_0^1 \mathbb E\sum_{i\ {\rm 横向}}
                  |\partial_{i,T} Q_t(Z_t^v)|^2\,dv\,dt
                      \ge \frac{c |I|^2\Gamma^2}{|B| n^{-\theta}} .
       \quad}                                                       \tag{3}
$$
$|\partial_{i,T}|$ 所测的是桥上一点的 $T$ 坐标导数。左边甚至只须保留两份自旋在该处的 $T$ 分量有差异的位置。可以固定每一步的时间只用 $[1/4,3/4]$，此时 $|I|\asymp n$。

若普通居中自由立方盒有沿柱方向不平移不变的聚点，按[端场积分选样](../../../ising-to-o-n/work/infrared/hodge.md#两个不同平面的整体旋转)，沿相应尺寸列可取一张实际柱，满足 $\Gamma\ge cD/\log(2n)$。此处去掉该文的中间场即可。具体地，在[四图端场积分](../../../ising-to-o-n/work/ising-ii/prism/obstacle.md#障碍场的存在和总压强代价)四张图中都把中间场取零，零端场代价消失。取上述两端方向时，强场锁定仍在每个原端给出相同方向而约掉外侧延伸。混合导数由余维二支配控制，且 $\Gamma$ 仍至多为 $\min(A/(at),A/(as))$，其中 $t,s$ 为两端各自的齐次强度，这是 $X$ 方向的均值公式。故仍可由同一积分挑出所需样本。

于是 (3) 的左侧至少为
$$
                         cD\, n^\theta/\log^2(2n),
$$
而在 $v=0,1$ 两端，乃至在左场的 $T,Y$ 分量按任意固定角度转动后的实际桥上，梯度平方预算仍为 $CD$。后一说法只须将 $R\cdot T$ 沿旋转后的左轴和未受场横轴分解。在前一轴用 (1)，后一轴与 $U$ 的转动不改变左端场，故对数配分的二阶导数为零，同样的方差证明仍成立。特别地，一个充分条件是将这些实际桥的预算推广到 (3) 所用的直段，允许 $o(n^\theta/\log^2 n)$ 倍损失。直段上的两个中间层一般不服从原柱律，这个推广尚未得到。
