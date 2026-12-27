# 三个尺度的实际三荷乘积下界

**研究推导，待复核。** 设[三层尺度](../duplicate/scaled.md#结论)的三维零场最近邻球面、任意固定有限整数 $N\ge3$、偶周期磁化率端点原温度周期热力学极限与 W。取 $u\ll r\ll s$ 同为 $3/2<\rho<2$ 宽二荷纪录，$u,r$ 的磁核均有向外正则半径。$P_u,P_r$ 为对应盒中有界密度概率窗，$H_r,H_s$ 为固定紧壳中 $G(0,H_l)=1,\ \|H_l\|_\infty\lesssim1/(l^3 g_l)$ 的非负窗，$g_l=G(0,l e_1)$。写
$$
       \lambda_3(v,l)=\pi[z_{H_l}^3\bar z_{P_v}^3]/6,\qquad
                    d_l=b_l/g_l .
$$

## 结论

有
$$
          \boxed{\qquad
            \lambda_3(u,s)\gtrsim\lambda_3(u,r)\lambda_3(r,s).
             \qquad}                                               \tag{1}
$$
两个因子相对各自的 $(d_l/d_v)^2$ 都可趋零，此时[在二荷比单位下相乘](../duplicate/scaled.md#结论)没有在 (1) 的尺度上给误差。这里只给单向比较。常数只依赖给定的宽纪录、内核正则与窗参数。

按[实际三荷在普通窗之间的比较](compare.md#真实三荷比)，每边的外窗都可先改成标准光滑轴盒窗。$P_r$ 改成 $Q_{r/4}$ 均匀概率也只差 $1+o(1)$，由[纯弱远幂](absolute.md#纯弱远幂)。在 $r$ 尺度记
$$
   S_i=z_i/\sqrt{g_r},\quad K=G/g_r,\quad
    W=g_r H_s/G(P_u,H_s),\qquad X=-\mathrm i S(W),\quad
                              Y=-\mathrm i\bar S(P_u).
$$
分母趋一，用它使 $\pi[XY]=-1$。令
$$
       t=\pi[S(W)^2\bar S(P_r)^2]/2,\qquad
       \lambda=\pi[S(W)^3\bar S(P_r)^3]/6,\qquad q=d_r/d_u .
$$
仍用[三条弱远臂](thirdarm.md#结论)的标签 $C$，$P$ 表一枚 $P_u$。

## 三条远臂中的近对

在任意固定倍数的中间盒内，
$$
         \boxed{\quad C(3W-2P-h)\lesssim\lambda q\quad}             \tag{2}
$$
对任意 $h$ 一致。$q$ 有正底时直接用[三臂普通点界 (3)](thirdarm.md#保留一个可能很大的比值)。以下取 $q\to0$。先取 $h$ 离原点有 $r$ 级间隙。固定 $y\in Q_{C u}$，令
$$
       D=2W-h-y,\qquad A(i,j)=C(D+i-j)/C(D).
$$
$C(D)\asymp t$。设 $E=y+Q_{\delta u}$，$\delta$ 为[一枚固定远腿 (1)](../onset/fuse.md#一枚固定远腿)的常数。断言
$$
    A(i,y)\gtrsim d_u K(i,y),\qquad
       \operatorname{av}_{j\in E} A(i,j)\lesssim K(i,y)
                         \qquad(i\in E).                           \tag{3}
$$
确实在 $W-y$ 背景上用[四标签三角](../../large-charge/labelexchange.md#三角不等式)，计算 $C(W-y) C(D+i-y)$。主项和交叉项分别是
$$
 \begin{aligned}
       C(D)\, C(W-2y+i)&\gtrsim t d_u K(i,y),\\
       C(2W-2y)\, C(W-y+i-h)&\lesssim t d_r K(i,y).
 \end{aligned}
$$
第一项由上述一枚固定远腿式，第二项由[两团上界](../onset/pin.md#结论)及普通配对，$i$ 到 $h$ 的核有界。交叉项相对趋零，得前半。把末一枚 $-y$ 改成 $-j$，上界中分别用
$C(W-y+i-j)\lesssim K(i,j)+K(i,y)$、
$C(2W-y-j)\lesssim t$，得 $A(i,j)\lesssim K(i,j)+K(i,y)$。在 $E$ 上按 $j$ 平均，普通盒和及一范数轴下界给后半。

对 (3) 用[有向反平均值](../schur/report.md#结论)，起点 $W$，终点 $y$，再用[真二荷 (1)](thirdarm.md#结论)，得
$$
       \operatorname{av}_{j\in E} C(3W-h-y-j)
                 \lesssim \frac{C(3W-h-2y)}{d_u}
                 \lesssim \lambda q .
$$
令 $U(i,j)=C(3W-h-i-j)$。在 $2W-h$ 的背景上取 $W,-i,-j,-k$ 作四标签三角，伴随项 $C(2W-h-\cdot)$ 在上述扩大盒均与 $t$ 可比，故 $U(i,j)\lesssim U(i,k)+U(k,j)$。如[团平均 (5)](../onset/fuse.md#团平均与逐点界)用有限盒链，将 $P_u$ 两枚位置的平均由有限个上述中心平均上控。得与 $h$ 分离时的 (2)。最后取 $H$ 为分离区均匀窗，和 $3W-3H$ 冻结三枚 $W$，把 $-2P$ 一起交换过去，$C(3W-3H)\asymp\lambda$，换回后的普通表至多 $C\lambda$。由此得到任意 $h$ 的 (2)。

## 两枚与三枚的磁回归

设 $E(w),x,y$ 为[相反方向比较](opposite.md#结论)的普通磁 Wick 生成式及两根行，用本页的 $X,Y$。对与原点有固定间隙的同侧磁盒，沿共同子列有有界常数 $a\ge0$ 使
$$
     \boxed{\qquad
        \frac{\pi[X^3Y^2 E(w)]}{\lambda q}
               \simeq x^3y^2-(6+a)x^2y+(6+2a)x .
                 \qquad}                                          \tag{4}
$$
$\simeq$ 指每个固定阶的导数张量在 Hilbert–Schmidt 范数相差趋零。逐项说明将[该页的证明](opposite.md#初始表的方向值)移用到这里的输入。

* $j\le2,k\le2$ 的已知表用[三层尺度](../duplicate/scaled.md#结论)，其单位 $d_X,d_Y$ 分别与 $t,q$ 渐近等价。$j=3,k\le1$ 仍用实际 $\lambda$，其中一枚 $Y$ 直接对[原点平移](opposite.md#初始表的方向值)的一枚根版本按 $P_u$ 平均，证明对格距依赖的 $Q_{C u}$ 单点一致。
* 未知表的非负方向界用同一交换，公共背景为 $2W-P-h$，必要时在 $h$ 加一份有界密度固定窗。因此分母 $\gtrsim t$。唯一的三臂带两枚内腿的输入是 (2)。带两条 $W$ 的普通表用[两个小量同时提取](../duplicate/scaled.md#单侧输入与两个小量)，仍允许互距有正底的异号测试点及重合的同号测试点。
* 正负位置分开固定的[两次切片](opposite.md#在互离区域固定一侧)只用这些已知强逼近、分离点上界及 Rayleigh 式。近对插入把 $1-\tau Y^2/d$ 换为 $1-\tau Y^2/q$。一次磁腿由 (2) 上控。两枚异号磁腿的修正只须 $X^2Y^2/(tq)$，用[近对的四标签三角](absolute.md#二荷比幂与真实原点)，此时两交叉因子 $C(2W-P-i), C(W-2P+j)$ 分别为 $O(t),O(q)$，由上条所引三层输入。两枚同号磁腿同用该输入。故近对的平方一致可积性仍成立。
* 两根的极限行仍为 $1,\mathcal G$。作[相反均值报告](transport.md#报告及两列对偶测试)时取 $e_i=K(P,i)$，以本页的 $W$ 定 $a_i$，精确互配为 $-1$。因而两个系数的符号判定不变。

## 两端都保留实际三次单位

现在取 $A(f)=\pi[\bar S(P_u)^3 S(f)^3]/6$。将[两个 Hermite 零点的比较](corner.md#两端都用真实单位)中 $d$ 改为 $q$，$A$ 改为这里的 $A$，则其 (2)–(7) 均成立。确实所有熵权与共同背景交换都用同一 $P_u$ 的重复标签，所需 $C(2W-2P)\sim 2tq$ 由三层公式，$C(3W-2P-h)$ 用 (2)，已知表用 (4)。高阶方向估计中重复 $Y$ 从未与反号根位置作同点约去。小剂量比较和[固定倍率下界](unbalanced.md#只调内端)同样可把根改成 $S(P_u)$，因为[插入后的两点](reach.md#插入后的两点)只在共同背景上用非负窗四标签三角及抽去普通正腿，固定插入的稳定性只用非负方向。根势的归一化 $K(P,\cdot)$ 在所测固定中间壳上与 $K(0,\cdot)$ 一致相差 $o(1)$。

由此对该比较中的对偶窗 $F$，
$$
            \liminf_m\liminf_r A(W)/(\lambda A(F))\ge1 .
$$
[还原内壳](transport.md#还原内壳最低响应)时，每壳都用刚说明的固定倍率下界。$r$ 级轴盒最低响应由[普通窗比较 (1)](compare.md#结论)不小于 $\lambda_3(u,r)$ 的固定正倍数。因此对同一 $F$ 有 $A(F)\gtrsim\lambda_3(u,r)$，常数与壳数无关。代入即得 (1)。
