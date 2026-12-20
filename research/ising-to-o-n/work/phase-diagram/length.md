# Q1　有序点的有限返回游走有无穷平均长度

沿用[有限返回游走](return.md)的 $w_\beta(\gamma),v_y,l,\mathcal R_\beta$ 和[无限路径](infinite.md)的 $w_x=(N+2n_x)^{-1}$。前者是游走权，后者是访问权。记 $Q_R=[-R,R]^3$，$a=\nu(X_0^2-Y_0^2)$。以下先固定温度。存在正紧逆温区间和 $N$ 决定的正常数使
$$
 \boxed{\quad c a^2 R-C\ \le\
 \sum_{\gamma:0\to0} w_\beta(\gamma)
            \sum_{y\in Q_R} v_y
 \ \le C R \qquad (R\ge1).\quad}                                     \tag{1}
$$
在任意有序点 $a\ge m_*^4>0$，故 $\mathbb E_{\mathcal R_\beta}l=\infty$，尽管这份概率只给有限游走。这个结论不取任何临界极限。

## 一　两次旋转给出有限环的下界

令 $W(x,y)=\nu(Y_x Z_xY_y Z_y)$，$Y,Z$ 为两个横轴。由[横向四腿界](infinite.md)和反射正性已有 $0\le W(0,y)\le C/(1+|y|)^2$。这里证明
$$
                  \sum_{y\in Q_R} W(0,y)\ge c a^2 R.                \tag{2}
$$
令 $T=(Y+Z)/\sqrt2$，$U=(Y-Z)/\sqrt2$，以同一个生成元 $D$ 作旋转
$$
 D X_x=-f_x T_x,\qquad D T_x=f_x X_x,\qquad D U_x=0 .
$$
其中 $f=1$ 于 $Q_R$，在 $Q_{2R}$ 外为零，近邻差至多 $C/R$。记受影响边的负对数权为 $S$，$B=\sum_{x\in Q_R}Y_xZ_x$。因 $YZ=(T^2-U^2)/2$，有
$$
 \nu(D^2B)=a|Q_R|,\qquad
 \|D^2 S\|_\infty\le\beta\sum_{\{x,y\}}(f_x-f_y)^2\le C R .
$$
第二式利用每条键只看同一旋转群的两角之差。由有限窗条件分部积分 $\nu(DF)=\nu(F DS)$，得
$$
 \nu((D S)^2)=\nu(D^2 S)\le C R,\qquad
 \nu((D S)^4)=3\nu((D S)^2 D^2 S)\le C R^2.
$$
两次分部积分给
$$
 a|Q_R|=\nu\big[B((D S)^2-D^2 S)\big],\qquad \nu(B^2)\ge c a^2 R^4 .
$$
平移不变且 $W\ge0$，故 $|Q_R|\sum_{y\in Q_{2R}}W(0,y)\ge c a^2 R^4$。缩放半径即得 (2)，小半径也可直接以单点条件密度下界处理。

## 二　开环与一次额外访问

对 $y\ne0$ 有
$$
 L_y:=\sum_{\gamma:0\to0}w_\beta(\gamma)v_y
       =\frac2N\,\mathbb E_\beta\sum_{L\ {\rm finite}}
            w_0 n_0(L)n_y(L).                                      \tag{3}
$$
事实上在正场有限图插入两个 $Y_0$ 标签。长度正的标签路在原点删去两标签并接回配对后成为一条带指定访问的闭环。反向选择该配对时两标签分给两半边有两种方式，环色固定损失 $N$，额外的局部配对分母给 $w_0$。另计 $y$ 处的访问即乘 $n_y(L)$。长度零不贡献。先限长度至多 $k$ 再取撤场极限，只涉及有限范围。对 $k$ 单调收敛，用[闭标记路径有限](infinite.md)即得 (3)。当 $y=0$ 时正长度部分改乘 $n_0(L)+1$，加上长度零的 $\mathbb E_\beta w_0$，故 $L_0\le C$。

[两次切开闭环](strand.md)给
$$
 W(0,y)=\frac2N\,\mathbb E_\beta\sum_{L\ {\rm finite}}
       w_0 n_0(L) w_y n_y(L).
$$
所以 $L_y\ge N W(0,y)$。由 (2) 得 (1) 的下界。

## 三　去掉第二点的访问权

为证 $L_y\le C/(1+|y|)^2$，在撤场前有限图保留有场计数，并记
$$
 A=\frac2N\sum_{L\ {\rm closed}} w_0n_0(L)w_y n_y(L).
$$
(3) 的有限图右端为 $\mathbb E[(N+2n_y)A]$，至多 $C_N\mathbb E[e^{2n_y} A]$。将所有接触 $y$ 的格边及该点的场强都乘 $e$，即得
$$
 \mathbb E[e^{2n_y} A]=\frac{Z'}Z\,W'(0,y)\le C K'(0,y)^2.
$$
这里 $Z'/Z\le\exp((e-1)(6\beta+h))$，$K'$ 是改动后的横向二点。[横向四腿界](infinite.md)式 (2) 的两种证明都容许这种非齐次改动。

说明 $K'(0,y)\le C K(0,y)$。条件于除 $Y$ 外的投影，$Y$ 符号为零场铁磁 Ising。其高温展开中，分子按奇点 $0,y$ 对边子集求和，分母按空奇点集求和，权为所选边的 $\tanh J^{\rm sign}$ 之积。只增加至多六条边，各自该因子至多变为 $e$ 倍，分母不减，故条件二点至多增加到 $e^6$ 倍。投影边缘的密度比由原自旋改动的有界代价控制，给出所需比较。取极限时可先截断闭环长度再作非负单调收敛，故 $L_y\le C\nu(Y_0Y_y)^2$。求和证明 (1)。

## 四　变温比较中的发散与补偿

在有序点 $\alpha$ 定义只改变长度权的级数
$$
 R_\alpha(t)=N\sum_{\gamma:0\to0} w_\alpha(\gamma)t^l .
$$
则 $R_\alpha(1)=1-a(\alpha)<1$，但 $R_\alpha'(1-)=+\infty$，收敛半径恰好为一。故在[返回比较式 (3)](return.md)中，若把显式的 $(\beta/\alpha)^l$ 与总度数项的变化分开求导，前者单独积分已经发散。不能先对长度取期望再用有限常数吸收它。

还有一个跨温度的必要补偿量。令 $\beta>\alpha$，$s=\log(\beta/\alpha)$。由于 $R_\alpha(1)>0$，对每个 $\epsilon>0$，
$$
 \mathbb E_{\mathcal R_\alpha}
 \left[e^{\epsilon l}\mathbf1\left\{
 d_\beta(\gamma)/d_\alpha(\gamma)\ge e^{-(s-\epsilon)l}
 \right\}\right]
 \le \frac{1-a(\beta)}{1-a(\alpha)} .
$$
这由被积项在事件上至多为变温权比直接得到。在补偿缺口至少为 $\epsilon l$ 的部分，长度尾至多为指数阶。由于原律平均长度无穷，其余部分仍有无穷长度一阶矩。尚未控制这些长路补偿后的总权是否能恰好补满 $a(\alpha)$。
