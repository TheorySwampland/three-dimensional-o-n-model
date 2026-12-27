# 删去任意一束半竖列后的管口恒等式

**固定共形聚点上的推导，待复核。** 接[四区和竖列核 (1)、(5)](../screening/pipe.md)及[删锥的三个配对 (1)](opposite.md)。另用沿第三轴的格反射对称，适用于带号置换不变的 $Z$ 及等变的根和报告。管的截面可以任意选。对只看上端管口的指定配对，擦去这些竖列所生的变化是截面上的可加量，误差按管长指数小。

## 上端和下端

照[第二种四区](../screening/pipe.md#两种四区)写横坐标为 $a=(x,y)$，竖坐标为 $z$。取
$$
 \Lambda=B_{10N},\qquad S=B_N,\qquad O=\Lambda\setminus S,\qquad
 W=\{(x,y):x<0\}.
$$
按第三坐标把 $O$ 分为 $O_+$、$O_-$、$O_0$，分别对应 $z>N$、$z<-N$、$|z|\le N$。取任意预定
$$
           D\subset W\cap[-N/20,N/20]^2 .
$$
将 $S$ 分为四区，
$$
 \begin{aligned}
        G&=\{(a,z)\in S:a\in D,\ z\ge0\},\\
        U&=(S\cap\{x<0\})\setminus G,\\
        B&=S\cap\{x\ge0,\ y<0\},\qquad C=S\cap\{x\ge0,\ y\ge0\}.
 \end{aligned}
$$
方向次序取 $U,G,B,C$。仍按[删锥的记号](opposite.md#五个微分槽中的一个不动)在完整表 $q$ 下取密度。写
$$
 \begin{aligned}
    f_D q &= J\big(p_O(dp_U\wedge dp_G\wedge dp_B\wedge dp_C)(\xi)\big),\\
    b_E^D q &= J\big(p_G p_{O\setminus E}
                     (dp_U\wedge dp_E\wedge dp_B\wedge dp_C)(\xi)\big)
                                      \quad (E\subset O),\\
    F&=F_\Lambda,\qquad
    P_G F=E_q[F\mid X_{\Lambda\setminus G}].
 \end{aligned}
$$
以 $b_+^D,b_-^D,b_0^D$ 表上述三处的 $b_E^D$。各有号量都在包含 $G$ 的完整表上写。和 $P_G F$ 配对时也可先对它们作 $P_G$，即在 $b_E^D$ 的 $J$ 内把 $p_G$ 换成一。$F$ 是实际有限盒得分，采用[有孔配对 (1)](../comparison/star.md#量词和结论)的量词。

## 结论

以下给一组横截面上的数 $m_b$，$b\in W$，满足
$$
        |m_b|\le C e^{-c|b|},\qquad
        m(D)=\sum_{b\in D}m_b,\qquad
        \sum_{b\in W}m_b=J(H)/3 .
$$
有共同的 $c>0$，一致于上述全部 $D$，
$$
 \boxed{\begin{aligned}
       E_q[f_D F]&=m(D)+O(e^{-cN}),\\
       E_q[b_+^D F]&=J(H)/3-m(D)+O(e^{-cN}),\\
       E_q[b_+^D P_G F]&=J(H)/3+O(e^{-cN}).
 \end{aligned}}                                                    \tag{1}
$$
特别地
$$
                   E_q[b_+^D(P_G-1)F]=m(D)+O(e^{-cN}).             \tag{2}
$$
对每只横截面各自断言上述误差界，没对可能的截面个数作求和。$D$ 增删任一列 $b$ 时，(2) 的变化至多有上述指数误差，主项 $m_b$ 与其它列无关。若 $D=W\cap[-r,r]^2$，$1\le r\le N/20$，则 $E_q[b_+^D F]=O(e^{-c'r})$，常数与 $N$ 无关。另一方面若 $J(H)\ne0$，固定单独一列就能使 (2) 的极限非零。

## 单列数

写 $K(i,j,k,l)$ 为[四区计算](../screening/pipe.md#两种四区)的无穷格四点数。以 $W_\infty,B_\infty,C_\infty$ 表将 $W$、$B$ 的横截面和 $C$ 的横截面沿高度取整条轴，并去掉横向的盒截断。定义
$$
       m_b=-\sum_{i\in W_\infty,\ k\in B_\infty,\ l\in C_\infty}
             \max(0,z_i,z_k,z_l)\ K(i,(b,0),k,l).                  \tag{3}
$$
此和绝对收敛且有上面的指数上盖，因为三种横截面迫使每点横坐标都不超过直径加常数。和[横截面配对 (5)](../screening/pipe.md#只看一对竖列)相比，这里只把第二个活动位限在给定竖列，第一位仍取整个余区。因此不直接用双线性核的一行和。

把 $f_D$ 的四个方向分到单格，全部在 $S$ 内。由[改用有限盒得分](../comparison/star.md#把四面体的顶点移到块代表)，
$$
      E_q[f_D F]=
           \sum_{i\in U,\ j\in G,\ k\in B,\ l\in C} K(i,j,k,l)
                                              +O(e^{-cN}).
$$
先把 $i$ 的范围扩大到 $W_\infty\cap S$，因为 $i,j$ 都在 $G$ 的项按交错性相消。固定 $j=(b,t)$，$0\le t\le N$。其余三点的横向盒截断和高度下截断可去掉，误差按 $N$ 指数小，因为到 $j$ 的距离至少为 $cN$。现在给所有点减去高度 $t$，剩下三点的高度限制恰是
$$
              \max(0,z_i,z_k,z_l)\le N-t .
$$
对 $t$ 求和得到 $(N+1-\max(0,z_i,z_k,z_l))_+$。去掉正部的误差指数小。常数 $N+1$ 乘的全高度和为零，因为共同反射 $z\mapsto-z$ 保持横截面和 $(b,0)$，将 $K$ 变号。确实 $J$ 和根满足反射对称，而 $\xi$ 含三个平移的外积。这就得到 (3) 和 (1) 首行。

此首行的证明允许另取 $D=W\cap[-N,N]^2$。当 $b$ 远离轴时，用直径上盖同时估计延长前后的和即可。因此与所引[原四区 (1)](../screening/pipe.md#两种四区)比较得 $\sum_b m_b=J(H)/3$。

## 只在下端和侧边留保护环

和[删锥推导](opposite.md#五个微分槽中的一个不动)一样，逐取值有
$$
            f_D=-b_+^D-b_-^D-b_0^D,\qquad
                         P_G f_D=0.                               \tag{4}
$$
最后一式因 $G$ 活动。$G$ 为空时 $f_D=0$，仍成立。三份 $b$ 的任意固定阶矩都在共同多项式内。先看完整表。在 $b_0^D$ 的每个单格展开项里，横坐标落在 $O_0$ 的一枚与另外三枚中的某一枚距离至少为 $N$，因为 $U,B,C$ 使两轴都有非负和负的坐标。在靠内的一枚上取宽 $cN$ 的完整环，避开另两枚活动位，以[切口分解](../multiplication/slice.md#一个切口)及两枚微分各自的零边缘得
$$
                         E_q[b_0^D F]=O(e^{-cN}).
$$
对 $b_-^D$，把 $D$ 换为 $W\cap[-N,N]^2$ 只在 $U$ 中多删去一些高度非负的点。整格概率不变，单格方向列的变化只发生在这一带，因此也与 $O_-$ 上的活动点相隔至少 $N$，同理只改指数误差。换后 $U$ 全在负高度，此时 $b_+^D$ 的完整表配对亦指数小。(4) 和首行于是给原来的
$$
                         E_q[b_-^D F]=-J(H)/3+O(e^{-cN}).
$$
再用 (4) 得 (1) 第二行。

回到 $D\subset[-N/20,N/20]^2$。以 $(0,0,N/2)$ 为心，$G$ 在半宽 $N/2+1$ 的盒内，$O_-,O_0$ 均在半宽 $N-1$ 的盒外。因此[删锥 (2)](opposite.md#五个微分槽中的一个不动)的完整环论证给出
$$
       E_q[b_e^D P_G F]= E_q[b_e^D F]+O(e^{-cN}),
                        \qquad e\in\{-,0\}.
$$
用 (4) 及 $P_G f_D=0$ 即得 (1) 末行。$O_+$ 接触管口，未对它使用同一估计。上述公式尚未排除非零的 $m_b$。
