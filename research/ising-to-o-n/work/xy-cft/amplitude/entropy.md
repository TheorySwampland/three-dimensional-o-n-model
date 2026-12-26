# 同色线磁场与整张开边表的双向相对熵

**研究推导，待复核。** 对三维自由 XY，在[非零全格距极限](../normalization.md)下，给确定线施加总量为 $t/a_s$ 的场，所有振幅、另一色真号以及原来内部的全部 FK 开边共同组成的表，其加场前后的双向相对熵之和至多为 $Ct^4$。常数不依赖格距，也不要求线磁化的方差在体窗磁单位下有界。有限图上的版本只用同色场的单点谱上界和正关联，允许同时有任意非负正交场。

## 有限图结论

在[线磁场的模型](../channel/filament.md#一枚外腿的相对误差)中取 $X_i=p_i\cos\theta_i$，$Y_i=p_i\sin\theta_i$，$0\le p_i\le1$。边作用为 $J_{ij}(X_iX_j+Y_iY_j)$，场作用为 $h\cdot X+t\lambda\cdot Y$，其中 $J,h,\lambda,t$ 非负。用 $P$ 记 $t=0$ 时的全部横振幅 $r_i=|Y_i|$ 及其横向符号的内部 FK 开边表。可以附加全部 $X_i$ 真值。给定这张表后，横向每簇取独立公平号。记
$$
  L_C=\sum_{i\in C}\lambda_i r_i,\qquad x_C=tL_C,\qquad
  K(i,j)=\langle Y_iY_j\rangle_{h,0}.
$$
加场后沿用内部开边，即给定真号后只在等号边以 $1-e^{-2J_{ij}r_i r_j}$ 独立打开，不把新场边放进表里。新表 $P_t$ 相对旧表的密度为
$$
    \frac{W}{\mathbb E W},\qquad W=\prod_C\cosh x_C .
$$
在新表下给各簇独立赋号，均值为 $\tanh x_C$，就恢复了带场真自旋。故
$$
 \boxed{\quad
 D(P_t\Vert P)+D(P\Vert P_t)
      \le \frac{29}{24}\,t^4\mathbb E\sum_C L_C^4.
 \quad}                                                              \tag{1}
$$
右边用的完全是未加第二色场时的期望。还有
$$
      \mathbb E_t\sum_C\min(x_C^4,x_C)
                           \le C t^4\mathbb E\sum_C L_C^4 .           \tag{2}
$$

为证，先用[正交场中的单点谱表示 (2)](../channel/filament.md#一枚外腿的相对误差)，按 $\lambda$ 求和，得到
$$
      \mathbb E_t\sum_C x_C\tanh x_C
           =t\langle Y_\lambda\rangle_{h,t\lambda}
           \le t^2 K(\lambda,\lambda)=\mathbb E\sum_C x_C^2 .        \tag{3}
$$
另一方面，任意固定 $b>0$ 都有
$$
       \mathbb E_t\sum_C x_C\tanh(bx_C)
                                \ge\mathbb E\sum_C x_C\tanh(bx_C).
                                                                         \tag{4}
$$
这是因为 $W$ 和被积量都随振幅和开边递增，合并两簇时分别用 $\cosh(x+y)\ge\cosh x\cosh y$ 和 $\tanh$ 单调性。未加横场的表[联合正关联](../arm/cluster.md#单窗与任意远端)。附加的 $X$ 真号可在 (4) 中先平均掉。

对 $x\ge0$ 有
$$
 \begin{aligned}
     \log\cosh x&\le 2x\tanh x-x\tanh(3x/2),\\
     \log\cosh x&\ge x^2/2-x^4/12.
 \end{aligned}
$$
第一式因 $x\tanh x-\log\cosh x=\int_0^x u\,\operatorname{sech}^2u\,du\ge x^2\operatorname{sech}^2x/2$，而 $x(\tanh(3x/2)-\tanh x)$ 至多为同一个下界。第二式积分 $\tanh x\ge x-x^3/3$。于是由 (3)、(4)，
$$
 \begin{aligned}
    \mathbb E_t\log W
     &\le \mathbb E\sum_C(2x_C^2-x_C\tanh(3x_C/2))\\
     &\le \mathbb E\sum_C(x_C^2/2+9x_C^4/8).
 \end{aligned}
$$
减去 $\mathbb E\log W$，左边恰为两向相对熵之和，右边得到 (1)。用 (3) 减 (4) 在 $b=2$ 时的一半，再用
$$
 x\tanh x-\tfrac x2\tanh(2x)
       =\frac{x\tanh^3 x}{1+\tanh^2 x}
       \ge c\min(x^4,x)
$$
即得 (2)。

## 加权的一簇

对任意 $f\ge0$ 写 $F_C=\sum_{i\in C} f_i r_i$。同样的证明逐点给
$$
 \boxed{\quad
  \mathbb E_t\sum_C F_C\min(x_C^3,1)
              \le C\,\mathbb E\sum_C F_C\min(x_C^3,x_C) .
 \quad}                                                               \tag{5}
$$
确实 $\mathbb E_t\sum F_C\tanh x_C\le tK(f,\lambda)=\mathbb E\sum F_Cx_C$。用正关联减去 $(1/2)\mathbb E_t\sum F_C\tanh(2x_C)$，右侧被积量至多为 $C F_C\min(x_C^3,x_C)$，左侧用倍角恒等式即可。若 $tK(f,\lambda)>0$，以 $F_C L_C$ 在旧表抽簇，$F_C\tanh x_C$ 在新表抽簇，各自归一。记旧簇律为 $\Pr_*$。则
$$
   \frac{\langle Y_f\rangle_{h,t\lambda}}{tK(f,\lambda)}
      \ge \mathbb E_*\frac{\tanh x_C}{x_C}.
$$
在 $x_C=0$ 处取延拓。这由新表中 $F_C\tanh x_C$ 的总和对旧表的正关联比较得到。(5) 因而可把旧表取样下 $x_C$ 的小量条件传给新表取样。

## 线与接合

取三维临界自由 XY，$a_s^2=G_\infty(0,se_1)$，$G_\infty$ 为全格零场单分量二点。在[严格端点](../endpoint/strict.md)条件下 $1/2<\Delta<3/4$。在任意有限子图和任意削弱中，每层至多给一点权 $1/(s a_s)$，只用连续的 $s$ 层。由[单簇高矩 (1)](../channel/line.md#图和线)取 $k=4$，即得 (1)、(2) 右侧均为 $O(t^4)$。同样允许直径 $O(s)$ 的非负权满足
$$
      \sup_{x,1\le r\le s}(s/r)^d
                 \sum_{i\in Q_r(x)}\lambda_i\le C/a_s,
                       \qquad 3d>4\Delta,
$$
此时用[分散测度的四阶矩](content.md#测度型的单簇高矩)。

特别地，对任一表事件 $E$，若 $P_t(E)\ge b>0$，则
$$
           P(E)\ge \exp[-(Ct^4+\log 2)/b] .
$$
反向相同。还可将 $P$ 换成任意已抽出的路径及余振幅条件下的余图表，先选取依赖这份路径记录的线，再加同色场。允许按相同的条件核[补开](../arm/tunnel.md#余图到原图的独立补开)及恢复路径的并簇，因这不会增大相对熵。这里的补开仅是对两份表作同一个后处理，未断言带场后的表对应在原图先加同样的场再抽路。

因此只要能在固定 $t$ 的带场表中证明与给定路径接合的正概率，就能返回原余图。单凭 (1) 不能推出线场在已抽路的余图中仍产生足够大的窗响应。若给出各簇的横向真号，也不能继续使用 (1)，此时加场的二次代价一般不会抵消。
