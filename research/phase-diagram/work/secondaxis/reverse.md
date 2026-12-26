# 反向单臂的一荷分离率与增长模板

**研究推导，待复核。** 三维最近邻铁磁 XY，假设 $\beta_\chi<\beta_c$，在开温带内的同一满测温度集上工作。记 $c(P)$ 为零场自由态的整数荷矩，沿用[一枚场腿](arm.md)中的 $G,A,a_P$。$|x|$ 是最大范数。位置字母在荷表里表示一枚单位正荷，$o$ 表示原点。写 $R=|x|$。令 $\delta>0$ 满足全温带
$$
                 G(x)\gtrsim R^{-3/2+\delta},
$$
可取[磁化率端点的逐点下幂](../../../ising-to-o-n/work/xy-cft/axis/strict.md)再用 Ginibre。取 $\delta<1/2$。

## 结论

存在有限 $C_\beta,C$，使对于整数 $k,L\ge1$，支于 $Q_L$、总荷为一且 $\ell^1$ 范数至多 $k$ 的任意整数表 $P$，在 $R\ge C_\beta(1+L)^2$ 时
$$
       \boxed{\qquad
       \left|\log\frac{a_{2x-P}}{A(x)\,a_P}\right|
          \le C_\beta (2L)^{C k^2}
                 \frac{\log^C(2R)}{R^{3/4+\delta/2}} .
       \qquad}                                                       \tag{1}
$$
常数可在任一固定内部闭温带上选取，$C_\beta$ 允许随温度变化。$P$ 可依赖 $x$ 和温度。因而固定 $k$ 时允许小幂直径，固定 $P$ 时有严格超过 $3/4$ 的相对下幂。定性的[反向单臂极限](../../../ising-to-o-n/work/xy-threshold/dormant/cone.md#结论)在整个闭温带成立，此处的速率需要温度积分。

证明将[普通端的增长模板](../../../ising-to-o-n/work/xy-threshold/dormant/reach.md)改用到一个带无穷远腿的端点。损失的计算只用实际 $A(x)$，无需在 $R$ 假设 $A(x)\asymp\sqrt{c(2x-2o)}$。

## 两个远点形成的一荷模板的温度响应

对真键 $e=ij$ 也用 $e$ 表示 $i-j$。对任意总荷一的模板 $S$ 写
$$
           B_e(S)=\tfrac12(a_{S+e}+a_{S-e})-c(e)a_S .
$$
这是取 $\operatorname{Cov}(C_e,C_{S-b})/G(b)$ 再令 $|b|\to\infty$ 的极限，$C_U=\cos(U\cdot\theta)$。若 $S=2x-y$ 且 $|x-i|,|y-i|,|x-y|$ 都在 $[R/4,8R]$，则
$$
 \boxed{\qquad
     0\le B_e(2x-y)\lesssim_\beta R^{-3}\log^C(2R)\, A(x-y).
 \qquad}                                                            \tag{2}
$$
在这里 $R$ 可独立指定。只须平移 $i=o$ 并在二进半径上放宽距离区间。

固定 $[u,v]\subset(\beta_\chi,\beta_c)$。暂取齐次场 $h=R^{-B}$，其中 $B$ 是固定充分大的整数。令
$$
    D_e(x,y)=\operatorname{Cov}_h(C_e,C_{2x-y}),\qquad
              g_h(x,y)=c_h(2x-y).
$$
两者非负，且 $g_h(x,y)\ge M(h) G(x-y)^2$，见[双副本乘积下界](arm.md#逐方向的相对变化)。令 $E_R$ 表示三个距离均在 $[R/32,64R]$ 内的点对。则
$$
    \int_u^v \sum_{(x,y)\in E_R}\frac{D_e(x,y)}{g_h(x,y)}
                          \,d\beta\lesssim_{u,v,B} R^3\log(2R).
$$
事实上固定 $x-y$，把 $x$ 处的模板平移回原点，剩下的是不同真键上的场中对数导数。先在充分大的有限自由盒上用非负性放大至全部普通边，作温度积分后只剩两个端温处的对数矩之差。用 Fatou 送盒，固定正场取局部极限，较低温度参数处的矩至少是 $c h R^{-4}$，较高处至多一。位移共有 $O(R^3)$ 种。因而对几乎处处的温度，所有二进 $R$ 上的被积函数至多为 $C_\beta R^3\log^3(2R)$，可同时用于六个方向。

取 $B$ 足够大，由[一荷模板的统一场逼近 (5)](arm.md#一组位置可变的单荷系数)及[正场幂上界 (3)](../xy/endpoint.md#结论)，在 $E_R$ 上一致有
$$
 \left|\frac{g_h(x,y)}{M(h)}-A(x-y)\right|
   +\left|\frac{D_e(x,y)}{M(h)}-B_e(2x-y)\right|
                      \lesssim_\beta R^{-20}.
$$
这里单荷模板的腿数至多五，另用 $0\le c_h(e)-c(e)\le M(h)^2$。又由 $A(x-y)\ge G(x-y)^2\gtrsim R^{-4}$ 和[一访的相对差分 (1)](arm.md#结论)，在以任一待估点为中心、边长 $l=\lfloor R/\log^3(2R)\rfloor$ 的六维格盒中，$g_h$ 与中心值两边可比。

在这个小盒上用[正场分离解析图](../xy/direction.md#结论)将 $D_e$ 以次数 $O_B(\log R)$ 的多项式逼近，误差小于 $R^{-B-30}$。这里只有三处有界局部插入，分别在真键和两处远点。由逐坐标 Markov 不等式，多项式的实区间上确界至多是格点上确界的两倍，且在边长至少 $c_B l/\log^2(2R)$ 的某个小格盒上模长至少为上确界的一半。用 $D_e\ge0$，这给
$$
    \frac{D_e(x,y)}{g_h(x,y)}
      \lesssim_\beta
         \left(\frac{\log^5(2R)}R\right)^6
           \sum_{(x',y')\in E_R}\frac{D_e(x',y')}{g_h(x',y')}
                +R^{-20}.
$$
代回证明 (2)。在此固定 $B$ 后才取满测集。可取可数个内闭温带的并。

## 交换双荷的一枚端头

以下固定 $y$ 为 $x$ 关于原点的镜像位置，故 $G(y)=G(x)$。$y$ 在荷表中仍是一枚正荷。对 $P,P'$ 为 (1) 中的任意两表，有
$$
 \begin{aligned}
      (2L)^{-C k^2} A(x)\le a_{2x-P}&\le C_\beta (1+k)^2 A(x),\\
                a_{2x+y-P-P'}&\le C_\beta(1+k)^4 G(x)A(x).
 \end{aligned}                                                       \tag{3}
$$
为证上界，置 $T=P$ 或 $P+P'-y$。令 $b,v$ 为两个另外的远点，先送 $v$ 再送 $b$。考察
$$
                   c(2x-T-b)\,c(x-v).
$$
在[双份定向展开](../../../ising-to-o-n/work/switch/identity.md#定向数)中，差向散度是 $x+v-T-b$。从指定的 $x$ 正腿起按入出配对追踪。它或到 $T$ 中的一枚正标签 $z$，或到 $b$。沿这条开迹反号，并将新的端头保留标号，给
$$
 \begin{aligned}
 c(2x-T-b)c(x-v)
 &\le\sum_{z:T_z>0} T_z\, c(x-T+z-b)c(2x-z-v)\\
 &\quad +c(x-T)c(2x-b-v).
 \end{aligned}
$$
每个指定配偶下，反转在两份带标号的正负端头之间可逆，余下配对只需放开。除以 $G(v)G(b)$ 并依次取极限，最后一项因[零融合](../../../ising-to-o-n/work/xy-threshold/zero.md)的 $A(x-b)/G(b)\to0$ 消失。因此
$$
                  a_{2x-T}\le\sum_{z:T_z>0}T_z\,a_{x-T+z}\,A(x-z).
                                                                    \tag{4}
$$
所有 $z$ 均在 $Q_L$ 中。由 (1) 所需的距离条件及[一访的平移估计](arm.md#结论)，$A(x-z)\lesssim_\beta A(x)$。对 $T=P$ 用 $a_{x-T+z}\le C(1+k)$，因为取定义中的远腿并逐一枚举其正配偶即可。对 $T=P+P'-y$，在 $c(x+y-P-P'+z-b)$ 的差向配对中，近团总荷为负一，至少一枚近处负标签须配给 $x$ 或 $y$。交换该段并抽出相应普通二点，再对余下的一枚无穷远腿用前一上界，即有
$$
      a_{x+y-P-P'+z}\le C_\beta(1+k)^2 G(x) .
$$
这里 $G(x-j),G(y-j)\lesssim_\beta G(x)$ 对 $j\in Q_L$ 由[普通二点的相对差分](../xy/direction.md#在多项式小的量级上插值)给出。于是有 (3) 的两个上界。

为证下界，用[乘积下界](../../../ising-to-o-n/work/infrared/charged.md#证明)于 $2x-o-b$ 和 $P-o$，除以 $G(b)^2$ 再令 $|b|\to\infty$，
$$
                a_{2x-P}a_{2x+P-2o}\ge A(x)^2 c(P-o)^2.
$$
第二个因子用刚证的上界，$c(P-o)\ge(2L)^{-C k^2}$ 由[增长模板 (4)](../../../ising-to-o-n/work/xy-threshold/dormant/reach.md#两个预备估计)证明中的二叉树合并得到。这证明 (3)。

## 与相反方向的一枚普通腿比较

先设 $P-P'=e$ 为一条近邻键。对 $P,P'$ 和 $2x-b,y$ 两对一荷用[任意荷行列式 (3)](../../../ising-to-o-n/work/xy-threshold/rank.md#两对任意一荷)，除以 $G(b)^2$ 再取 $|b|\to\infty$，得
$$
   |a_{2x-P}c(P'-y)-a_{2x-P'}c(P-y)|^2
             \le 2 B_e(2x-y)\,a_{2x+y-P-P'} .
$$
真键端点距原点至多 $L$，故可用 (2)，且 $A(x-y)\le A(x)$ 由逐坐标位置比较。结合 (3) 得右边至多
$$
            C_\beta(1+k)^4 R^{-3}\log^C(2R)\,G(x) A(x)^2 .
$$
两乘积都至少为 $(2L)^{-Ck^2} A(x)G(x)$，普通因子的下界用[增长模板 (4)](../../../ising-to-o-n/work/xy-threshold/dormant/reach.md#两个预备估计)。于是
$$
     \left|\log \frac{a_{2x-P}\,c(P'-y)}{a_{2x-P'}\,c(P-y)}\right|
       \le C_\beta(2L)^{Ck^2}\frac{\log^C(2R)}{\sqrt{R^3 G(x)}}.
$$
至多 $3kL$ 次近邻移动可将 $P$ 移为 $o$，中间腿数可保持不超过 $k$。累加并使用 $G(x)\gtrsim R^{-3/2+\delta}$，即得 (1) 中 $a_P$ 暂换成 $c(P-y)/G(y)$ 的版本。

最后用[普通两团分离 (1)](../../../ising-to-o-n/work/xy-threshold/dormant/reach.md#沿反方向倍增)。其中末段的误差在每个倍增半径 $d$ 上含 $[d^3 G(z)]^{-1/2}$，$|z|=2d$。用同一个逐点下幂即把该项改成 $O(d^{-3/4-\delta/2})$，收敛的几何求和保留此指数，故可换回 $a_P$。以上步骤的满测集只须对有理端点的内闭温带取交。

一个直接推论是，固定 $P$ 时误差 $a_{2x-P}-a_P A(x)$ 在 $x$ 上平方可和。确实由[一访上界 (6)](../xy/endpoint.md#用单臂传递普通磁窗)或 $A(x)\le G(x)$ 及普通红外界，误差至多为 $C_{\beta,P}R^{-7/4-\delta/2}\log^C(2R)$。
