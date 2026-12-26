# 同一截面的四片流与分离两流的反向估计

**原格推导，待复核。** 接[两次反射的四流下界](../current/rectangle.md)。这里把两张反射面都放在流键的切向，四片落在同一截面。若正距两流很小，四流的下界升到两流读数的倒数平方。只比较正距磁轴值，允许调温、磁接触和磁盒和相对轴值无界。

## 定理

在三维零场最近邻余弦 XY 的全格自由态取 $0<\beta\le\beta_\chi$，用[单键记号](../bound/strip.md)。在格坐标 $(t,u,v)$ 上取大整数 $R$，置
$$
 \begin{aligned}
   H&=\{t=0\},\quad S=\{u=R/2\},\quad K=\{v=-R/2\},\\
   j(f)&=\tfrac12\sum_{u,v} f(u,v)
      \big(j_0(-1,u,v)+j_0(0,u,v)\big),\\
   w(u,v)&=\chi(u/R)\chi(v/R),\qquad
   T_R=\Big\langle\prod_{D\in\{1,S,K,KS\}} j(Dw)\Big\rangle .
 \end{aligned}
$$
两张切向镜面也表示相应反射，允许过点或过键。$0\le\chi\le1$ 是支在 $(-1/8,1/8)$ 内、在 $[-1/16,1/16]$ 为一的固定光滑偶函数。四片彼此距离至少 $3R/4$。实际取整数净流时每片按同样权重读法向键，四个窗没有共同键，所以四点相等。

存在固定 $0<c_0<1/100$，下列结论成立。对给定 $D_0<\infty$，假设
$$
       b=g(R),\qquad g(\lfloor c_0 R\rfloor)\le D_0 b,
       \qquad g(6R)\ge b/D_0.
$$
常数 $c>0$ 可依赖 $D_0,\chi$，不依赖实际逆温。对所有充分大的 $R$ 置 $W_R=R^4N(\lfloor c_0 R\rfloor)$。则
$$
        \boxed{\qquad W_R\le c\quad\Longrightarrow\quad
                  W_R\sqrt{T_R}\ge c .\qquad}                      \tag{1}
$$
特别在[固定倍率轴值可比](../bound/rate.md#结论)的任何一列上，若所有正距两流在 $R^4$ 单位趋零，则 $T_R\to+\infty$。这里的 $T_R$ 是一张面上的读数。末节另将它转成四个互离的固定光滑体积窗。

## 一条体对角线与两个磁场分量

点 $x=(-R,-R,-R)$，$y=(-R,R,R)$，上撇号是 $H$ 反射。取[流出号](../current/port.md)，用 $J_f(q)$ 表示 $j(f)$ 权下的整数流带荷均值，除以真空配分。对 $0<\beta\le\beta_\chi$，以下几种反射上界均成立。

* 若一个键和两枚磁点沿坐标或面对角方向留有固定比例空带，磁点也相互分离，则该键一次流插入绝对值至多 $C b R^{-2}\sqrt{W_R}$。
* 若两枚键有固定比例正距，任取方向的角流二点绝对值至多 $C R^{-4} W_R$。

这里所需空带和点距均有固定的几何下界，取 $c_0$ 比这些常数充分小。第一条对磁端的反射范数用跨组或组内正距的复 Wick 比较，第二条沿最大间距坐标反射。流端反射平方按[同温两轴比较](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)控制。面对角反射时仍由第二条估计键及其像，见[斜面端口](../current/extra.md#面对角的同一结论)。

有
$$
   J_w(x-y')=G(x-y')+O(b\sqrt{W_R}+b/R),\qquad
   J_w(x-y)=O(b\sqrt{W_R}).                                        \tag{2}
$$
第二式用 $t$ 方向直接反射。第一式用沿体对角线的管。取格点势
$$
       \xi(t,u,v)=\ell(t)\chi((u-t)/R)\chi((v-t)/R),
$$
其中 $\ell$ 在 $-2R\le t<0$ 为一，在 $t=0$ 为半，在其余层为零。两端势差一。对每条边的起点减终点作乘积差分，$\ell$ 在 $0$ 两旁的下跳给 $J_w$，横向系数按面点取值，逐边误差 $O(1/R)$。按[逐面绝对和](../current/port.md#结论)，这两层的总误差为 $O(b/R)$。后盖与两源沿 $t$ 方向分离，管壁各段与两源沿 $u-t$ 或 $v-t$ 方向分离。壁和后盖的系数绝对和为 $O(R^2)$，由前述反射界得 (2)。这里 $G(x-y')\ge g(6R)$，上界来自坐标压缩。

记
$$
          X_p=(z_p+z_{p'})/2,\qquad Y_p=(z_p-z_{p'})/(2\mathrm i).
$$
$X$ 关于 $H$ 为偶，$Y,j$ 为奇。由 $J_f(q)=\mathrm i\langle z^q j(f)\rangle$ 及 (2)，
$$
       |\langle Y_x\overline X_y j(w)\rangle|
        =\tfrac12|J_w(x-y')+J_w(x-y)|\ge c_1 b                      \tag{3}
$$
于 $W_R$ 足够小且 $R$ 足够大时。相位约定不影响绝对值。

## 第一次切向反射后只留下三类连接

沿 $S$ 隔开 $y,y'$ 与 $x,x'$ 及流片。写 $a=Sx=(-R,2R,-R)$，$f=w$，$h=Sw$。$X_y$ 的镜像平方至多 $C b$。由 (3) 和反射 Cauchy，
$$
        P:=\langle Y_x\overline Y_a j(f)j(h)\rangle\ge c_2 b .
                                                                    \tag{4}
$$
为使用 $H$ 的折叠，先固定 $R$，对关于 $H$ 对称的自由盒作配对。下文的有限盒等式都在送盒极限后用于全格的 (4)。切向镜面的反射正性只在全格上用。

以 $I_f,I_h$ 表示这两枚面权下的整数流。记 $q_d=x-a,\ q_p=x-a'$。两片没有共同键，故
$$
       P=\tfrac12\big([q_p;I_f I_h]-[q_d;I_f I_h]\big).
$$
在[过点的镜面折叠](port.md#四条腿的配对)中，这两个表的总方向外荷同为 $x-a$。差方向在 $q_p$ 下两腿同正，必都到面。在 $q_d$ 下，分为两腿直连的 $d$ 类以及两腿都到面的一类。后者反转 $a$ 到面的段即与 $q_p$ 保权对应。

对每一条没有外腿的面到面差方向迹，记两端为 $u,v$。定义
$$
               M=\sum_{\rm 迹}\big(f(u)h(v)+h(u)f(v)\big).
$$
不计面内边，端口只读从内区到面的半边。每条迹反向公平，端口符号相反。因两片不交，未标迹对 $I_f I_h$ 的条件均值合计为 $-M/4$，不同迹的交叉项相消。对 $q_p$ 中两条外腿的面端 $u_x,u_a$，置 $L=f(u_x)h(u_a)+f(u_a)h(u_x)$。它们贡献 $L/4$，在 $q_d$ 两腿都到面时贡献 $-L/4$。因此
$$
        P=\tfrac18 [d;M]+\tfrac14[q_p;L],\qquad
        0\le[q_p;L]\le 2J_f(q_p).                                 \tag{5}
$$
方括号 $[d;\cdot]$ 是 $q_d$ 的直连部分，分母仍为真空配分。最后一式用两腿同号及 $0\le h\le1$。$x,a'$ 均在 $v=-R$，片 $f$ 在 $|v|\le R/8$，故 $J_f(q_p)\le C b\sqrt{W_R}$。由 (4)–(5)，在全格极限有 $[d;M]\ge c_3 b$。即使不先选取配对弱极限，由 (5) 及有号上界也有这一量的同一下极限。

## 披露内积与第二次切向反射

置 $B=x+x'-a-a'$。在真空下披露全部差方向触面迹及其总方向定向。记披露权 $d\rho$，余图两层都有相同的荷 $s$，取
$$
           Z=Z_K(s),\qquad V=Z_K(s+x-a),\qquad p=\sqrt{t_x t_a}\le1
$$
于[弱化余图](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)。这里 $Z_K$ 的下标指余图，与反射 $K$ 分开。$M$ 只读已披露部分。[直连内积](port.md#直连的加权内积)取零个旧外对，给
$$
    [d;M]=\int M p Z V\,d\rho,\quad
    [0;M]=\int M Z^2\,d\rho,\quad [B;M]=\int M V^2\,d\rho .
$$
在 $B$ 下总方向加 $2(x-a)$，差方向无额外外端。因而 $[0;M]$ 和 $[B;M]$ 分别为 $4\langle j(f)j(h)\rangle$ 和 $4\langle z^B j(f)j(h)\rangle$。对各有限盒用 Cauchy，再送耗尽得
$$
     c_3^2 b^2
       \le 16\langle j(f)j(h)\rangle
                  \langle z^B j(f)j(h)\rangle .                     \tag{6}
$$
第一项至多 $C W_R$。第二项沿 $K$ 隔开全部磁腿与两枚流片。四磁腿的镜像平方至多 $C b^4$，因为全部八个位置两两正距分离。于是
$$
                 \langle z^B j(f)j(h)\rangle\le C b^2\sqrt{T_R}.
$$
代入 (6) 得 (1)。两次反射之间取出了一个无源的**二点**因子。只用两次反射而不分开直连项和到面项，将只给出常数级的四点下界。

## 四个固定光滑体积窗

还有一组与 $R$ 无关的实光滑紧支一形式 $A,DA,KA,KDA$，支撑彼此正距分离，记
$$
       T_R^{\rm vol}=\Big\langle
          \prod_{E\in\{1,D,K,KD\}}j_R(EA)\Big\rangle ,
$$
这里 $j_R$ 按格距 $1/R$ 作[逐键积分](../current/start.md)。在本节选取的新几何中也有
$$
          \boxed{\quad W_R\le c\quad\Longrightarrow\quad
                            W_R\sqrt{T_R^{\rm vol}}\ge c .\quad}    \tag{7}
$$
可把前文的 $c_0,c$ 再缩小。先规定 $R$ 为充分大且为一个固定整数的倍数，使所有反射都是格点镜面。任意格距的读法见末段。此处直接用三次反射，不需要把面上四点取迹的估计倒推给体积平均。

以下坐标均按 $R$ 缩放。取 $d=1/8$，
$$
       X=(-1,-1,-1-d),\qquad Y=-X .
$$
本节两磁点的下界改用 $g(7R)\ge b/D_0$，也可由原假设和正转移的对数凸性得到，允许改变常数。将 $\epsilon=1/1024$ 固定，选非负光滑偶函数 $\varphi$ 支在 $(-\epsilon,\epsilon)$，积分一。选光滑 $0\le\lambda,\mu\le1$，$\lambda$ 为偶，在 $[-2\epsilon,2\epsilon]$ 为一，支于 $(-3\epsilon,3\epsilon)$。$\mu$ 取偶，在 $[-d-2\epsilon,d+2\epsilon]$ 为一，支于 $(-d-3\epsilon,d+3\epsilon)$。置
$$
   B=\varphi(t)\lambda(u-t)\mu(v-u)\,dt .
$$
沿用 (2) 的管壁估计，取势为 $\lambda(u-t)\mu(v-u)$ 乘 $t$ 方向原函数，后者从 $-2$ 附近的零升至一，越过 $X$，再以导数 $-\varphi$ 降到零。两侧壁导数支撑分别沿 $u-t$ 和 $v-u$ 与两磁点隔开，后盖沿 $t$ 隔开。故
$$
    |\langle z_X\bar z_Y j_R(B)\rangle|\ge c_4 b
$$
于 $W_R$ 足够小时。势空间梯度直接用线积分，有精确的格点势差。用光滑 $0\le\gamma\le1$ 满足 $\gamma(q)+\gamma(-q)=1$，在 $q\le-\epsilon$ 为零。令 $U=\gamma(v-u)B$。中心反号交换两源，角流翻向，磁共轭也翻转该读数，故两片贡献相等。因此
$$
                     |\langle z_X\bar z_Y j_R(U)\rangle|
                               \ge c_4 b/2.                         \tag{8}
$$

现在依次使用三张镜面，以下的 $S,D,K$ 也表示所列镜面的反射，
$$
       S:\ u=1/2,\qquad D:\ v-u=-d/2,\qquad K:\ u+v=1-d/2 .
$$
令 $A=SU$。三次操作都保留 $dt$ 方向。

* $S$ 将 $Y$ 与 $X,U$ 隔开，$SX=(-1,2,-1-d)$。由 (8)，
    $$
         c_5 b\le
         P_1=\langle z_X\bar z_{SX} j_R(U)j_R(A)\rangle.
    $$
* $D$ 把 $U$ **单独**隔开。确实 $U$ 上 $v-u\ge-\epsilon$，$X,SX$ 上依次为 $-d,-3-d$。$A$ 上 $v-u\le -1+d+11\epsilon$。反射 Cauchy 给出
    $$
      P_1^2\le C W_R
         \Big\langle z_X\bar z_{SX}\bar z_{DX} z_{DSX}
                                j_R(A)j_R(DA)\Big\rangle .
    $$
    这里真空二点因子使用 $U,DU$ 的固定正距及两枚窗各为 $O(R^2)$ 的系数绝对和。
* $K$ 隔开最后两枚流与四个磁点。确实 $D$ 保持 $u+v$，$X,SX$ 的该投影是 $-2-d,1-d$，$A$ 上却有 $u+v\ge 1-\epsilon$。四磁点及其 $K$ 像全部互离，反射平方至多 $C b^4$。于是上式右端至多 $C W_R b^2\sqrt{T_R^{\rm vol}}$。$D,K$ 垂直，故 $A,DA$ 及其 $K$ 像的支撑确实两两分离。

这就证明了 (7)。任意实 $R\to\infty$ 可改用 $R_*=16\lfloor R/16\rfloor$ 实施构造，磁上、下界和流上界取对应固定比例，利用单调性及预留空隙即可。改回所给 $1/R$ 格距时，四个测试各自按 $R_*/R$ 伸缩，连同一形式的逆长度因子。这四组测试在各自严格互离的固定紧支光滑测试空间中收敛。若每组固定的互离四窗都有有限极限，按[逐槽一致有界](../current/rectangle.md#只用一次分离磁协方差选取短尺度)，变化的测试也可传极限。没有四窗极限输入时，(7) 直接用于这组伸缩测试。

(1)、(7) 的四点下界也能用于整数流的四阶累积量，只须从完整矩减去 $O(W_R^2)$ 的三项配对。本文尚无独立的原格四点上界去排除其发散。
