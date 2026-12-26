# 两枚纵向标签的经线根与逐点三点式

研究推导，待复核。有限铁磁球面图，任意固定 $N\ge2$，沿 $X$ 轴施加非负实场 $h_i$。另一根实单位轴取 $Y\perp X$。允许原图在 $X,Y$ 平面外另有任意实场和负半定单点二次项。记归一读数
$$
 \begin{aligned}
     L&=\langle X_a X_b\rangle,\qquad
     T=\langle Y_a Y_b\rangle,\qquad D=L-T,\\
     A_i&=\langle Y_i X_a Y_b\rangle,\qquad
     B_i=\langle Y_i Y_a X_b\rangle ,
                         \qquad \partial_i=\partial_{h_i}.
 \end{aligned}
$$
$a,b$ 可为点，或任意权重非负的两张表，例如 $X_a=\sum_j a_j X_j$，允许两表重合。$L$ 是非中心化的二点。给定平面外全部坐标，用实际半径的条件圆周图，平面符号与同号荷的展开给 $T,D,A_i,B_i\ge0$。允许实场为零。

## 尖锐的逐点式

对每一处场导数都有
$$
  \boxed{\qquad
       |T\partial_i L-L\partial_i T|
                    \le\sqrt{LT}\,(A_i+B_i),\qquad
       \sum_i h_i A_i=\sum_i h_i B_i=D .
          \qquad}                                                   \tag{1}
$$
更准确地，$0<T\le L$ 时，
$$
       |T\partial_i L-L\partial_i T|
                   \le L\min_{\substack{0\le u,v\le1\\uv=T/L}}
                                     (u A_i+v B_i).                 \tag{2}
$$
若 $A_i,B_i$ 的较小者至少是较大者乘 $T/L$，(2) 的右侧为 $2\sqrt{LT A_i B_i}$。否则为 $L\min(A_i,B_i)+T\max(A_i,B_i)$。

若 $0<T<L$，写
$$
       d(h)=\operatorname{artanh}\sqrt{T/L}
                =\operatorname{arsinh}\sqrt{T/D}.
$$
有
$$
   \boxed{\qquad
       |\partial_{\log h_i} d|\le
                       \frac{h_i(A_i+B_i)}{2D},\qquad
               \sum_i|\partial_{\log h_i}d|\le1 .
            \qquad}                                                \tag{3}
$$
因此场逐点改变时，$d$ 的改变量至多为对数场改变量的最大值。不变的零场位置可忽略。这里的根来自**插入两枚标签**，与两处实场本身的[相对角根](../contraction/pencil.md)不同。仅有一处单点球面、$a=b$ 为该点时，$D$ 在 $h\downarrow0$ 等价于正常数乘 $h^2$，$T\to1/N$，故 (3) 的常数一不能统一减小。

## 在零点读两个荷导数

只需先证 $0<T<L$。令 $u,v\in(0,1)$ 满足 $uv=T/L$，选 $r,s$ 使 $\tanh r=u,\ \tanh s=v$。对复数 $w$，将各点同面外场换成
$$
                    h_i(\cosh w\, X_i+\mathrm i\sinh w\, Y_i).
$$
再插入两枚固定的标签
$$
                    X_a-\mathrm i u Y_a,\qquad X_b-\mathrm i v Y_b .
$$
记结果为 $F(w)$，归一分母取原实场的配分。任意 $\Re w$ 以及 $|\Im w|<\pi/2$ 时，若 $h_i>0$，两种荷源的系数 $h_i e^{\pm w}/2$ 都在开右半平面。标签是沿非负荷方向的微分。因此由[两种荷的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，$F(w)\ne0$，且在任一点再沿 $X_i\pm\mathrm iY_i$ 添源的对数导数实部非负。确实，先对稳定逼近作两次方向微分，所用单变量多项式的根都在闭左半平面，取对数导数再过极限。实场正、两张表非零时由角展开排除恒零。以下可先让全部 $h_i$ 正。

对共同转角先在实正交群上换元，再解析延拓，将全部场转回原实场。标签变为
$$
     \frac{\cosh(w+r) X_a-\mathrm i\sinh(w+r)Y_a}{\cosh r},
         \qquad
     \frac{\cosh(w+s) X_b-\mathrm i\sinh(w+s)Y_b}{\cosh s}.
$$
故在 $w_0=\mathrm i\pi/2$，两标签恰为 $\mathrm i u X_a+Y_a$ 和 $\mathrm i v X_b+Y_b$，$F(w_0)=T-uv L=0$。对 $w$ 微分有
$$
                      F'(w_0)=-(u+v)D<0 .
$$
特别地，当两标签均取 $X$、即 $r=s=0$ 时，相应函数为 $T+D\cosh^2 w$，它的根包括 $d(h)+\mathrm i\pi/2$。上面分开的 $r,s$ 是按各自的方向先移两标签。

在原变量中于 $i$ 处再插入 $X_i\pm\mathrm iY_i$，所得读数于 $w_0$ 为纯虚数 $\mathrm i c_\pm$。这由转回实场后按 $Y$ 的反号即可看出。又
$$
          F(w_0-\mathrm i\epsilon)
                       =\mathrm i\epsilon(u+v)D+O(\epsilon^2).
$$
由上述两个对数导数实部非负，$c_+,c_-\ge0$。在 $w_0$ 处分别对实场系数 $h_i$ 求偏导，以及只在第 $i$ 处对 $w$ 求偏导再除以 $h_i$。恰在原坐标中，这两种插入是 $-Y_i$ 和 $\mathrm i X_i$，依次写为
$$
  \tfrac{\mathrm i}{2}\big[(X_i+\mathrm iY_i)-(X_i-\mathrm iY_i)\big],
   \qquad
  \tfrac{\mathrm i}{2}\big[(X_i+\mathrm iY_i)+(X_i-\mathrm iY_i)\big].
$$
所得读数分别为 $(c_--c_+)/2$ 和 $-(c_++c_-)/2$。第一项的绝对值不超过第二项的相反数。换回实场后，第一项为 $\partial_i T-uv\partial_i L$，分母的导数在 $F(w_0)=0$ 处没有贡献。第二项为 $-(u A_i+v B_i)$。因此得到 (2)，端点取连续极限。取 $u=v=\sqrt{T/L}$ 即得 (1) 首式。由平面共同转动，分别对 $X_aY_b,Y_a X_b$ 作一次 Ward 分部得到 (1) 末式。对 $d$ 求导即得 (3)。

若 $a,b$ 非空，实场全正时 $D>0$，由同号荷展开保留两标签与场的配对。若 $T=0$，则两表间没有相通的分量，$T$ 及全部导数为零。这里连通性按正耦合边理解，条件于正交补坐标后各非退化半径几乎处处非零。一般零背景场点由连续性传递 (1)，$D=0,\ T>0$ 时也给出 (2)。
