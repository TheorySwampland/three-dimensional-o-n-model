# 用保持两份等长的线性变换串联

研究推导，待复核。沿用[球谐次数](weyl.md)中的记号，$S=x+y,T=1+xy,F_{ab}=S^aT^b$。对于两份球面的同时卷积，证明
$$
          \boxed{\quad \min(b,d)\le1\ \Longrightarrow\
               F_{ab}*F_{cd}\in\mathbb R_{\ge0}[S,T]\quad}            \tag{1}
$$
对 $a,c$ 及另一侧的双线次数均无限制。这加强了[每侧至多一次双线的计算](weyl.md#允许每侧一次-t-的任意次数)。

## 递推

令 $s,t$ 为独立的均匀单位方向，$e,f$ 是固定单位向量，$e',f'$ 满足 $|e'|^2=|f'|^2=R$，以后取 $R=1$。写
$$
    X=s\cdot e,\quad Y=t\cdot f,\quad U=s\cdot e',\quad V=t\cdot f',
    \qquad A=X+Y,\quad B=1+XY,\quad C=U+V .
$$
本节置 $x=e\cdot e',y=f\cdot f'$，$S=x+y,T=R+xy$。考察
$$
                 H_{ab;c}=\mathbb E[A^a B^b C^c].
$$
它是 $R,S,T$ 的多项式，按三者权重分别为 $2,1,2$ 齐次次数为 $c$。由球面配对及两份交换对称性即可看出。记
$$
       \mathcal B=2(T-R)\partial_R+S\partial_S+S^2\partial_T,\qquad
       k=2(N-1)+a+c+2(b-1).
$$
对 $b\ge1$ 有
$$
      k H_{ab;c}=(k+a+\mathcal B)H_{a,b-1;c}
                              +(b-1) H_{a+2,b-2;c}.                  \tag{2}
$$

为证此式，用两份球面的 Laplace 算子之和 $L$，写 $\Gamma(g,h)$ 为切梯度内积。因 $LB=-2(N-1)(B-1)$，对 $A^a B^{b-1} C^c$ 分部积分，使用
$$
\begin{aligned}
      \Gamma(B,B)&=A^2+2B-2B^2,\\
      \Gamma(B,A)&=A-(B-1)A,\\
      \Gamma(B,C)&=xY+yX-(B-1)C.
\end{aligned}
$$
其中 $c\mathbb E[A^a B^{b-1} C^{c-1}(xY+yX)]$ 恰为 $\mathcal B H_{a,b-1;c}$。事实上取 $e',f'$ 的速度分别为 $y e,x f$，则 $C$ 的速度为 $xY+yX$，两长度平方的速度同为 $2xy$，$S,T$ 的速度为 $S,S^2$。沿此向量场局部流动保持两长度相等，故可对上面的三变量多项式求导。整理即得 (2)。

初值 $b=0$ 由[两侧单线幂的展开](weyl.md#二步路的正展开)和 $R$ 的齐次延拓可知非负。具体地，$R=1$ 时每一项 $S^i T^j$ 的权重 $i+2j\le c$，且与 $c$ 同奇偶，延拓时乘 $R^{(c-i-2j)/2}$。在 $R^lS^i T^j$ 上，
$$
      (k+a+\mathcal B)R^l S^i T^j
       =(k+a-2l+i)R^lS^i T^j+2lR^{l-1}S^i T^{j+1}
                                    +jR^lS^{i+2}T^{j-1}.
$$
首个系数至少为 $2(N-1)$，所以 (2) 归纳得全部 $H_{ab;c}$ 的非负展开。取 $R=1$ 即为 $F_{ab}*S^c$。

最后由[球面 Laplace 算子的系数公式](weyl.md#允许每侧一次-t-的任意次数)，
$$
        F_{ab}*F_{c,1}
          =\frac{\mathcal L+(c+2)(c+N)}{2(c+2)(c+1)}
                               (F_{ab}*S^{c+2}).
$$
括号内的权重至多 $c+2$，故右侧的算子保持系数非负，得到 (1)。

## 另一侧再添双线时的差别

在 $R=1$ 时把 $D=1+UV$ 插入，上述分部积分会产生
$$
      \Gamma(B,D)=xYV+yXU-2(B-1)(D-1).
$$
其中 $xYV+yXU$ 与外向量变换作用于 $UV$ 得到的 $yXV+xYU$ 不同。两者之和为 $C(xY+yX)$，各自都不由 $S,T$ 和已求出的外导数直接给出。这里仍缺一般的正递推。
