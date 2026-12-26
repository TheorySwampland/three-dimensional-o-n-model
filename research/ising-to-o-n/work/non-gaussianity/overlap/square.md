# 四个不同角度对三点核的联合上界

**研究推导，待复核。** 用[同向族判据](parallel.md)的设定，固定有限 $N\ge3$，三维零场最近邻、偶周期磁化率端点，先取原温度的周期热力学极限，W、$3/2<\rho<2$ 宽二荷纪录及整核饱和。以下把四个空间点的四份三点值与三种平面四点亏损联系起来。只需前三色。

## 记号和结论

取任意四个不同位置 $x_1,\ldots,x_4$，写 $G_{ij}=G(x_i-x_j)$。$H$ 沿用[真镜面三点](../frame/half.md#陈述)的单位，令
$$
    h_{ijk}=\frac{H(x_i,x_j,x_k)}
                       {\alpha^3 G_{ij}G_{jk}G_{ki}},\qquad
    h_*=\sum_{i<j<k}h_{ijk}.
$$
给四个位置的三种无序二二划分编号 $1,2,3$。划分 $\lambda=ij|kl$ 对应
$$
     d_\lambda=\sqrt{G_{ij}G_{kl}},\qquad
     \delta_\lambda=
       16\big(G_{ik}G_{jl}+G_{il}G_{jk}\big)^2
                  -M(x_i,x_j;x_k,x_l)/\alpha^4\ge0 .
$$
$M$ 是前引[平面四点](parallel.md#三点和四点的联合约束)，非负差来自两正两负的实根检验。

每个 $\lambda$ 令 $a_\lambda,b_\lambda,c_\lambda$ 为三个 $d$ 中仅将 $d_\lambda$ 加倍后的一张表，次序不拘。置
$$
   F_\lambda(u)=u^2-4(a_\lambda+b_\lambda+c_\lambda)u
                        +4(a_\lambda^2+b_\lambda^2+c_\lambda^2).
$$
则
$$
 \boxed{\qquad
   \sum_{\lambda=1}^3\max_{\{u:F_\lambda(u)\le0\}}
       \left[F_\lambda(u)^2-2d_1d_2d_3 h_* u\right]
                   \ \ge\ 9\sum_{\lambda=1}^3\delta_\lambda .
         \qquad}                                                     \tag{1}
$$
每个取最大值的区间都严格在正半轴。

例如正四面体边长 $s$，$\bar h=h_*/4$，得
$$
  8\bar h\le
   \max_{\,|t-8|\le\sqrt{40}}
    \frac{(t^2-16t+24)^2-3\sum_\lambda\delta_\lambda/G(s)^4}{t}.
                                                                    \tag{2}
$$
舍去亏损，在 $t_0=(8+2\sqrt{34})/3$ 处取得无亏损最大值，故
$$
        \bar h\le\frac{(t_0^2-16t_0+24)^2}{8t_0}<28 .
$$
正四面体可取顶点为 $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ 的同一正倍数。此时四个面的读数相同，只须用立方格的对称性，不必先证任意真空三点在全空间旋转下不变。这个上界比[两处以外同向](parallel.md#三点和四点的联合约束)的单独三点常数 $32$ 小，仍未达到[半空间反证](../frame/half.md#陈述)所需的 $8$。

## 匹配多项式的常数差

取四个实锥零方向 $e_i$，两两内积 $p_{ij}$，指复双线性内积。写
$$
           r_{ij|kl}=p_{ij}p_{kl},\qquad G'_{ij}=p_{ij}G_{ij}.
$$
用[各点磁平移](parallel.md#独立改变每处磁平移)得到实稳定多项式 $P$，各点变量记为 $X_i$。去除 $\alpha$ 与源指数的单位、每点总符号都同该处。令 $F$ 为四点的匹配多项式，边权为 $-2G'_{ij}$，未配点权为 $X_i$。则
$$
  P=F^2-\sum_{\{i,j,k\}}h_{ijk}\,G'_{ij}G'_{jk}G'_{ki}\,X_l^2
                           +T(r_1,r_2,r_3) ,                        \tag{3}
$$
其中三元子集取遍四种选择，$l$ 为剩下的一点。由[两张匹配表](parallel.md#两张匹配表)的同一计数，含磁端的开链及两点闭链已由 $F^2$ 给出，三点闭链必用三条边各一次，故乘三份方向内积。只余四点常数项未识别。

$T$ 是依赖位置的二次齐次式。确实在未平移的四个二荷上作实配对，每点同向两腿不能自配，故要么两份双边，要么一条四圈。其方向因子分别是 $r_i^2$ 或 $r_i r_j$。各指定配法的系数可先沿共同子列取极限，因取全部不同方向时逐项非负且有界，见[分离的任意混色上界](../duplicate/mixed.md#配对的每一条边)。$F^2$ 的常数也是同类式。这一步不需要从测得的角矩反演每一条圈。

在划分 $\lambda$ 两组上分别取同一个正、同一个负平面方向，则 $r$ 的第 $\lambda$ 项为零，另两项为一，$T$ 的值就是 $-\delta_\lambda$。再取前三色中的四个零方向
$$
             (1,\mathrm i\cos t,\mathrm i\sin t),\qquad
                 t=0,\ \pi/2,\ \pi,\ 3\pi/2 .
$$
把第 $\lambda$ 划分的两对各放在相对角上，其余内积为一。这时 $r$ 的第 $\lambda$ 项为四，另两项为一，记 $T$ 的值为 $T_\lambda$。直接按每个二次单项式检验可得
$$
                     \sum_\lambda T_\lambda=-9\sum_\lambda\delta_\lambda .
                                                                    \tag{4}
$$
平方项在三张角表上的系数和为 $18$，在三张平面表上为 $2$。交叉项分别为 $9$ 和 $1$。

## 取正直线

在第 $\lambda$ 张角表，用 $X_i=s_i t$，$s_i>0,\ \prod_i s_i=1$。选择 $s_i$ 使任一对对边的
$G'_{ij}/(s_i s_j)$ 相等。具体令
$$
         \log s_i+\log s_j=\tfrac12\log(G'_{ij}/G'_{kl}).
$$
三个含编号一的方程加上四个对数之和为零，是可逆的线性方程组。取到的等值就是各自的几何平均，恰为 $a_\lambda,b_\lambda,c_\lambda$。此时 $F=F_\lambda(t^2)$，且三点项的每个几何因子都是 $a_\lambda b_\lambda c_\lambda=2d_1d_2d_3$。于是 (3) 给出四次多项式
$$
                Q(u)=F_\lambda(u)^2-2d_1d_2d_3 h_*u+T_\lambda,
                   \qquad u=t^2 .
$$
$Q$ 的四根均实非负，因 $P$ 在此正直线上只有实根。取 $Q'$ 的中间根 $u_0$。交错给 $Q(u_0)\ge0$ 及 $Q''(u_0)\le0$，允许重根。后者即
$$
       2 F_\lambda'(u_0)^2+4 F_\lambda(u_0)\le0 .
$$
故 (1) 左侧每个最大值都至少为 $-T_\lambda$，求和用 (4) 即证。正四面体时 $u=tG(s)$ 再除以 $G(s)^4$ 得 (2)。
