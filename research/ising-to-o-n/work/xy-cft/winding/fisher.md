# 柱与周期切口在增长精度下的磁报告

**原格条件定理，研究推导待复核。** 三维最近邻自由 XY 取 $\beta_\chi$，另假设[非零磁场全格距极限](../normalization.md)。记
$$
 a_R^2=\langle z_0\bar z_{R e_1}\rangle_\infty,\qquad
            1/2<\Delta<3/4,\qquad 2\Delta<D_2\le3/2,
$$
$a_R$ 正规变化于 $-\Delta$，$D_2$ 是[真二荷指数](../pole/exponent.md)。取
$$
          \Delta/D_2<\theta<1/2,\qquad \delta=1-2\theta,\qquad
          T=1+\max_{1\le l\le R}\mathcal T_l ,
$$
$\mathcal T_l$ 为[标准固定端柱](../../os/vector/twist.md#把三维环带压到一个标准柱体)的真实角曲率。这里用全部历史上界，也可对二进 $R$ 只取二进历史，由[较短柱比较](../../lee/spectrum.md#较短柱体与纪录半径)改变常数即可。

## 同一精度费用用于面和体

取有限自由子图或各边长至少 $R$ 的周期长方体。允许普通边减弱及任意非负纵场。给定点集 $B$ 上的真角 $V$ 或其独立后处理。令 $f$ 是观测点上的非负表，总质量至多一，支撑距 $B$ 和纵场都至少 $cR$。取任意 $t\ge0$，
$$
    \lambda_i=t f_i/a_R^2,\qquad
                \mathcal Y_i=\sqrt{\lambda_i}\,s_i+Z_i ,
$$
$Z_i$ 是独立标准平面高斯。假设对某个 $2\le d\le3$，
$$
              f(Q_l(x))\le C_0(l/R)^d\qquad(1\le l\le R).           \tag{1}
$$
周期图上用周期距离。$J$ 同时转动所有报告，保持 $V$ 不动。则
$$
 \boxed{\quad I(\mathcal Y:V)+I_J(\mathcal Y,V)
                    \le C\left(t T^{1-\delta}+t^{1/\delta}\right).
         \quad}                                                     \tag{2}
$$
常数与 $t,R$ 无关。包含整张中面或整个中段，总剂量相同时两者费用相同。没有要求 $f$ 有下密度。

另取标准柱删去两个固定端面后留下的场 $h=u+v$。在两份相同的柱间加上述 $\lambda_i$，用[层间差核](rung.md) $K^-=K_1^-$。此时 (1) 只须 $\Delta/\theta<d\le3$，即对任意 $d>2\Delta$ 可在给定 $d$ 后选 $\theta>\Delta/\min(d,D_2)$。有
$$
 \boxed{\begin{aligned}
       0\le\mathcal T_R-u^{\mathsf T}K^-v
              &\le C\left(t T^{1-\delta}+t^{1/\delta}\right),\\
    \|\sqrt f K^-\sqrt f\|
              &\le a_R^2/(2t)\qquad (t>0).
 \end{aligned}}                                                     \tag{3}
$$
这里 $\sqrt f$ 表对角阵。于是在历史纪录处，$t=c_\eta T^\delta$、$c_\eta>0$ 足够小时保留至少 $(1-\eta)\mathcal T_R$，同时使横向算子上界缩小 $T^\delta$ 倍。与[保留角曲率 (6)](retain.md#贴片和厚层)的任意削弱相比，这是普通边完整、几何与竖边预先指定的双层图。

## 在原尺度选择辅助纵场

在[单层补场](rung.md#给定远端真角的报告)的图上取去掉 $B$ 后的普通边，$h$ 含把 $B$ 钉正产生的场。记
$$
                 U=T^\theta+t^{\theta/\delta},\qquad
                 H=h+L a_R U\Lambda\mathbf1
                    =h+L t U f/a_R .
$$
$L$ 是待定大常数。取 $\nu=\theta/(1-\theta)$，有
$$
             \sup_{i:f_i>0}m_i(H)
                   \le C a_R\{T^\theta+(L t U)^\nu\}
                   \le C(1+L^\nu)a_R U.                            \tag{4}
$$
确实在每个 $i$ 周围取半径 $c' R$ 的盒，$c'$ 足够小。补全缺边及缺点，再把盒外固定到正向，便只剩普通格盒。由[正场次可加](../../lee/response.md#正场与分离源)，边界场的贡献用[稀疏窗一臂界 (1)](../arm/coarse.md#结论)，其余贡献用[一般正磁窗 (2)](../arm/spread.md#结论)，取该文的 $q=1/\theta<\min(d,D_2)/\Delta$。最后 $U\ge t^{\nu/(1-\nu)}$，故 $(tU)^\nu\le U$。

取 $L$ 充分大，使得 (4) 右边至多 $L a_R U/6$。于是由[单层场检验](rung.md#单层场的选取)，有
$$
          A=\sqrt\Lambda K_H\sqrt\Lambda,\qquad
          \|A\|\le1/6,\qquad
          N=\sum_i\lambda_i m_i(H)^2
                   \le C t U^2
                   \le C'(tT^{1-\delta}+t^{1/\delta}).              \tag{5}
$$
将 (5) 用于[竖边估计 (2)](rung.md#竖边的三个估计)已经证明 (3)。

## 四步迹只在最长边上支付距离

现在 $d\ge2$。取 $p>2\Delta$ 足够接近 $2\Delta$，使得
$$
                 3d>4p,\qquad \frac{d}{d-p}<\frac1\delta .
$$
写 $k(i,j)=K_H(i,j)/a_R^2$，$l_{ij}=1+|i-j|_\infty$。有
$$
      0\le k(i,j)\le C[(R/l_{ij})^p+T^{2\theta}],\qquad
                 \sum_j f_j k(i,j)\le 1/(6t)                      \tag{6}
$$
于 $f$ 的支撑上，取 $t>0$。后一式由 (4) 和 $K_H H=m(H)$。前一式先撤场。在自由子图上只需增边至全格。周期图上若两点距离小于 $R/16$，取能一起容纳两点的普通小盒，余量至少 $R/16$，把盒外钉正。由[单层点积比较](../arm/vacuum.md#记号与抽路)，两点积至多为盒内零场点积加两均值的乘积。若更远则在两点分别取互不接触的盒，钉正后只剩两均值的乘积。用一臂界和正规变化即得。

把 $\operatorname{Tr}A^4$ 写成四个位置按 $f$ 积分，四条边各有因子 $t k$。每只圈选择一条最长边。若该边 $l_{ij}\ge R$，或 $(R/l_{ij})^p\le T^{2\theta}$，按 (6) 以 $C t T^{2\theta}$ 估计该边，余三步各按行和，合计至多 $C t T^{2\theta}$。其余按最长边的 $l_{ij}/R$ 作二进档，记档长 $r\le1$。最长边支付 $C t r^{-p}$，余三步的受限行和各至多为
$$
       C\min\{1,t r^{d-p}\}.
$$
这里任一更短的边均由 (6) 的距离项控制，按 (1) 及 $d>p$ 几何求和。于是
$$
   \operatorname{Tr}A^4
         \le C t T^{2\theta}
            + C\sum_{r\le1}^{\rm dyad} t r^{-p}
                                      \min\{1,t r^{d-p}\}^3 .
$$
$t\le1$ 时和至多 $C t^4$，$t\ge1$ 时在 $r=t^{-1/(d-p)}$ 分开求和得 $C t^{d/(d-p)}$，两者均可吸收到 (2)。代入[匹配参考 (3)](rung.md#给定远端真角的报告)即证。这里无需假设二次或三次迹有界。

## 周期热迹还须控制的部分

在边长 $R$ 的偶立方环面取[两道真实消边报告](read.md)的记号与 $C_{a,b}$，令
$$
                 x=\min\{1,t/(R^2a_R^2)\}.
$$
第一道切口先给两层各自精度 $2\beta_\chi x$ 的独立报告，再把同一横向位置两数等权相加并归一，即得精度 $x$ 的切口报告。另一道的全部报告可由相距半周期的两层真角给出。以两层均匀概率用 (2)，按[双精度互信息公式](read.md#消边报告与压强)，
$$
             \int_0^x\int_0^1 E\|C_{a,b}\|_{\rm HS}^2\,db\,da
                \le C\left(t T^{1-\delta}+t^{1/\delta}\right).       \tag{7}
$$
交换两道切口同样成立。故在无界纪录处，任取 $t=o(T^\delta)$，两条带合计只付 $o(T)$。特别在[固定端二值试验](../charge/report.md#定理)上取角 $\pm T^{-1/2+\rho}$，$0<2\rho<\delta$，由 (2) 及沿旋转轨道的 Hellinger 估计，当 $t=o(T^{\delta-2\rho})$ 时整段报告仍分不清两端同号的两种情形。这里没有由 (7) 得出余下 $[x,1]^2$ 上的积分小，也没有假定热迹与同尺度 $T$ 有线性下界。

## 体积磁张量的阶乘指数

另取 $4\Delta<d\le3$，写归一磁场坐标为 $S_i=\sqrt{f_i}s_i/a_R$，两个分量都保留。对任意给定的 $V$，有
$$
      \boxed{\quad
        \left\|E[S^{\otimes n}\mid V]\right\|_{\rm HS}^{1/n}
                         \le C(T+n)^\theta\qquad(n\ge1).
      \quad}                                                       \tag{8}
$$
特别在零场自由子图、没有 $V$ 时可把 $T$ 换成一，亦可取全格零场自由态。因此[磁张量的阶乘增益](../arm/moment.md#全阶与报告)中 (1)、(2) 的 $1/2-\epsilon$ 均可取任意 $\theta>\Delta/D_2$ 且 $\theta<1/2$。这里只在体积窗援引该文的报告后处理。

事实上 $E[e^{t S\cdot S'}\mid V]$ 的第 $n$ 项恰为 $t^n\|E[S^{\otimes n}\mid V]\|_{\rm HS}^2/n!$，其中 $S'$ 为给定 $V$ 后的独立副本。对真角表逐份用[对齐后的增压 (2)](rung.md#竖边的三个估计)。此时取 $2\Delta<p<d/2$，在 $\operatorname{Tr}A^2$ 里凡 (6) 首项的距离幂占优者，按 (1) 直接给 $C t^2$，否则去掉一条边支付 $C t T^{2\theta}$，另一条按行和。因而重叠增压至多为
$$
                 C(t T^{2\theta}+t^2+t^{1/\delta}).
$$
若没有原场和记录、且无周期缝，(4) 不需边界场，(6) 可直接放大到全格，两处均可令 $T=1$。任意记录后处理的矩上界由条件 Jensen 保留。取 $t=n/(T+n)^{2\theta}$，注意 $2\delta<1$，上式至多 $C'n$。保留第 $n$ 项并用 $n!\le n^n$ 得 (8)。零场取自由穷竭再用 $n^{\theta n}\le e^{\theta n}(n!)^\theta$ 即得所述阶乘指数。
