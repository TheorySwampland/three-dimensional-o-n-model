# 把磁化率和李杨边的温度估计延伸到零质量端

**条件定理，研究推导待复核。** 先取[正质量温段的假设](motion.md)，用临界标准柱上界、[热磁尺度](../thermal/block.md)的 $d_0<2,\ \Delta_*<1$。每方向 $b_R(t)=\beta_\chi-t/T_R$，$0\le t\le T<\infty$。取[质量幂的 Lipschitz 界](../thermal/lipschitz.md)所用
$$
               y=3-2\gamma,\qquad 1/2<\gamma<1 .
$$
这里 $y$ 是**从当前尺度向外**延伸的上指数，同[磁远尾](sharp.md)使用的向内指数 $3-d_0$ 可以不同。

## 全格距上的换算

记 $m_R(t)=Rm_{\rm ax}(b_R(t))$，$0\le t_1\le T$，$M=m_R(t_1)>0$。用相关长度和热单位
$$
       S=\max(R,\lceil R/M\rceil),\qquad D=S/R,\qquad
       x=(t-t_1)D^y,\qquad b(x)=b_R(t_1+xD^{-y}).
$$
以 $S$ 的**临界**磁单位计
$$
       U(x)=\frac{\chi(b(x))}{X_S},\qquad
       B(x)=\big(S^3v_S\alpha_{b(x)}\big)^{-2}.
$$
存在固定 $\delta>0,C,q<\infty$，在 $|x|\le\delta$ 上
$$
 \boxed{\begin{aligned}
        0<U(x),B(x)&\le C,\\
        |\partial_x^j U(x)|&\le C^{j+1}(j!)^{3/2},\\
        |\partial_x\log U(x)|&\le C\log^{5/2}(2+C/U(x)),\\
              |B(x)-B(0)|&\le C |x|\log^q(2/|x|).
 \end{aligned}}                                                       \tag{1}
$$
末行在 $x=0$ 连续解释。这里不要求 $S/R$ 有界，也不要求 $S$ 磁单位下有任何真实磁信号。常数只随临界输入和 $T$。不对 $B$ 主张导数存在。

## 相关长度上的热磁系数

按[相关长度处的温带](../thermal/length.md#在一枚真实相关长度处留出均匀温带)，$|x|\le4\delta$ 时
$$
     0<b(x)\le\beta_\chi,\qquad
           c\le S m_{\rm ax}(b(x))\le C,\qquad D\asymp_T M^{-1}.
$$
可缩小 $\delta$，使 $0\le t_1+xD^{-y}\le T+1$。上式的实际正质量保证第一处不等号右侧也是严格的。用[改用当温作基准 (4)](../thermal/length.md#改用当温作基准)
$$
          p'_s=p_s\ (s\le R),\qquad
          p'_s=p_R(R/s)^{2\gamma}\ (s>R),\qquad T'_S=T_R D^y .
$$
在每个上述实际基温 $b(x)$，全尺度有 $h_{b(x)}(s)\le C_T p'_s$，$p'$ 仍有小于二的上指数。初始热单标和真空配对都改在 $b(x)$ 计算。普通磁窗仍用 $v_s$。由 $b(x)\le\beta_\chi$，单磁全正边界上盖、逐色 Wick 上盖和 $v_s/v_l\le C(l/s)^{\Delta_*}$ 一律可取临界常数。

对边长 $NS$ 的立方环面，$N$ 为足够大的二幂，令
$$
          \Psi_N(x,H)=
         S^3[P_{NS}(b(x),H/(S^3v_S))-P_{NS}(b(x),0)] .
$$
全格取 $N=\infty$。其李杨测度 $\lambda_{N,x}$ 以 $H$ 为变量，记支撑上端 $B_N(x)$，$B_\infty=B$。以下结论与[正隙温段的整数胞](motion.md#环面上的逐阶温度界)相同，
$$
          \big|\partial_x^j\int s^k\,d\lambda_{N,x}(s)\big|
                    \le C^{j+k+1}(j!)^{3/2}.                        \tag{2}
$$
说明无界 $D$ 时的常数。

* 在 $b(x)$ 上作单胞小扰动，只需使用 $p'$、$T'_S$ 和改后的磁窗上盖。按[临界起步的近热对](../thermal/block.md#局部解析估计与二阶响应)及[环面系数估计 (4)](../thermal/pressure.md#环面上的热表)的证明，支在固定倍数 $S$ 内的热磁表，减去 $b(x)$ 的一阶均值及零磁热真空配对后，复增量在固定盘内有统一上界。局部反项和原证明相同，跨面热对的求和指数 $4-2\max(d_0,2\gamma)>0$。小环面零场真空余量用临界上盖，见[低于临界的环面估计](../thermal/screen.md)。在实纵场 $|H|\le2$ 时，分母可下压至无场，分子在镜像后只多一份同尺度有界磁表。故[多胞对数的局部界 (3)](mixed.md#用平移的棋盘取得复局部界)和[联合缩盘](joint.md#单胞界与周期压力)的单胞系数界成立。此时温度增量的基点已经是 $b(x)$，无需按 $S$ 计费原来从 $\beta_\chi$ 到 $b(x)$ 的全部温差。
* 远处曲率以 $S m_{\rm ax}(b(x))\asymp1$ 作指数上盖。因而[实增量的分离误差](mixed.md#实轴上的两组远处增量)及[周期压强误差 (3)](joint.md#单胞界与周期压力)在同一新单位有效。这里只在原格实区间内挪动 $x$，无须已知 $M$ 对 $t$ 的导数。联合复表仍沿一条使实轴增量为减键、加正纵场的曲线插值，真实外场为负时先反号。故[三阶减除后的缩盘 (2)](joint.md#棋盘与一次复曲线)的证明给半径 $c/\sqrt N$。固定 $x$ 作展开时所有胞按当前真实均值和二阶量中心化，改回热反项只用同一基温的局部系数比较。具体地，有场与无场取差，零场热真空的一、二次项相消。单胞有场均值之差及热方差之差由同一复局部界取对数的前两阶系数控制。
* 在小盘比较 $\Psi_N$ 与 $\Psi_{2N}$，按[二幂望远镜](joint.md#在缩盘上比较两个周期)，各有限周期及全格的温度导数有统一 $C^{j+1}(j!)^{3/2}$ 界。这里可以直接用每个实 $H$ 处的两份磁增压之差展开，中心值有界，故只需上一项中相消后的确定多项式。在所有 $|x|\le 3\delta$ 使用相同常数。由几何谱尾截断，$\chi(b(x))\le C X_S$；[周期磁压强](torus.md)先按 $\ell=\max(1,\lceil1/m_{\rm ax}\rceil)\asymp S$、$\chi(b(x))$ 给共同磁盘。改以 $H$ 为变量只需 $\chi(b(x))/X_S$ 的上界，因为根坐标乘 $\chi(b(x))\ell^3/(X_S S^3)\le C$。在共同磁盘用[实温高阶差分](partial.md#可迭代的高阶差分)，再取磁系数便得 (2)。

取 $N=\infty,\ k=0$ 后乘四即给 (1) 的 $U$ 导数界。$U$ 的上界已由几何尾给出，$B$ 的上界来自同一个无零盘。

## 用单调性作相对估计

$U$ 随 $x$ 不增，且严格正。对 $|x|\le\delta$ 和任意 $n\ge2$，在 $[x,x+c/\sqrt n]$ 用 $U$ 于左端的 $n-1$ 次 Taylor 多项式。$c$ 足够小使区间落在 $[-2\delta,2\delta]$，余项模至多 $2^{-n}$，由 (1) 第二行即可。此多项式在该区间上模至多 $U(x)+2^{-n}$，在左端的导数恰为 $U'(x)$。用区间的 Markov 多项式不等式，
$$
                 |U'(x)|\le C n^{5/2}(U(x)+2^{-n}).
$$
取第一个 $2^{-n}\le U(x)$ 的 $n\ge2$，即得对数导数界。特别在某序列上 $U(0)$ 很小，也只需按其对数支付相对变化的费用。

## 没有统一端点下界时

[正隙温段的支撑引理](motion.md#一个支撑上端引理)只在其 (5) 用到端点下界与近端质量。事实上去掉 $b(v)\ge\eta$，改要求
$$
          \lambda_v([b(v)-d,b(v)])\ge c d^3
                     \qquad (0<d\le\min(d_0',b(v)/4))              \tag{3}
$$
即可。该页选择的差为 $d=b(v_1)-b(v_0)$，故在大端 $b(v_1)\ge d$，能取 $d/4$ 的内段，保留 $c h^3$ 的下界。多项式、圆盘及直径估计未在任一处除以 $b(v)$，末端 $O(h^4)$ 仍给矛盾。

现在证明环面测度满足 (3)，不先要求 $\chi(b(x))/X_S$ 有正下界。以下固定 $x$，省略它。由[幂矩比较与最近根估计 (1)、(3)](edge.md#有限根的原子和线性多项式次数)，
$$
         |B_N-B|\le C N^{-2}\log^2(2+N).
$$
对固定系数底数、次数 $\le\epsilon N$ 的多项式，测度积分相差 $\le Ce^{-cN}$。同 (2) 证明中的尺度换算，根坐标及质量的因子只有上界也够，原来的 $NS/\ell\asymp N$。共同支撑在 $[0,B_0]$，$B_0\ge1$ 一致，环面上 $B_N$ 处有原子质量至少 $N^{-3}B_N$。

先取全格，$d\le \min(d_0',B/2)$。选二幂 $N\asymp D_1 d^{-1/2}\log(2/d)$，$D_1$ 充分大使 $|B_N-B|\le d/16$。用[端点平台](edge.md#在端点附近保留一个平台)在 $[0,\max(B,B_N)]$ 取 $0\le P\le1$，距上端 $d/8$ 内至少 $1/2$，距上端 $d$ 外至多 $\epsilon_1 dN^{-3}$。尾部精度只多一项 $\log(1/d)$，故次数仍可小于 $\epsilon N$。于是环面原子给全格的 $[B-d,B]$ 至少 $c dN^{-3}$，即 $\gtrsim d^{5/2}/\log^3(2/d)$。取回任意环面，$d\le \min(d_0',B_N/4)$。若 $N\le D_1d^{-1/2}\log(2/d)$ 直接取环面原子，否则端点距离至多 $d/16$，再以同一平台将全格上端下方 $d/16$ 的权重传回。平台尾部取所需权重的固定小倍数，所得下界仍是 $c d^{5/2}/\log^3(2/d)\ge c' d^3$。故 (3) 成立。

在 $|x|\le\delta$ 对有限环面应用改后的支撑引理，周期参数按[原先正弦换元](motion.md#环面上的逐阶温度界)。共同的常数与 $D$ 无关，送 $N\to\infty$ 给 (1) 最后一行。

## 加临界磁流投影时的全段连续模

再取[真实端点和磁化率](radius.md)的全部输入。记
$$
        \mu(t)=\mathfrak m(t),\qquad
        d_\Phi=3-\Delta,\qquad k_0=3-a>0,\qquad
        \sigma=\frac{d_\Phi k_0}{3-2\Delta}.
$$
$\chi_t$ 与 $\mathcal A(t)$ 定义见该页，$\chi_t=\infty$ 时倒数为零。则在 $0\le t,t'\le T$，$u=|t-t'|\le1/2$，有
$$
 \boxed{\begin{aligned}
  |\chi_t^{-1}-\chi_{t'}^{-1}|
       &\le C \left[u\log^{5/2}(2/u)\right]^{k_0/y},\\
  |\mathcal A(t)-\mathcal A(t')|
       &\le C \left[u\log^q(2/u)\right]^{
                         \min(1,\sigma/(y+2d_\Phi-2\sigma))} .
 \end{aligned}}                                                       \tag{4}
$$
在正质量开集还有
$$
          0\le-\partial_t\log\chi_t
                       \le C \mu(t)^{-y}\log^{5/2}(2+C/\mu(t)).
                                                                    \tag{5}
$$
没有假定所有正剂量开隙。

取 $t_1=\max(t,t')$，$\mu=\mu(t_1)$。若为零，两差均为零。若严格正，固定 $t_1$ 后送格距，$D\to D_*=\max(1,1/\mu)$，$v_S/v_R\to D_*^{-\Delta}$。在 $|t-t_1|\le c\mu^y$ 内，两个实际剂量的极限质量均与 $\mu$ 同阶，由[质量幂连续性](../thermal/lipschitz.md#回到原温带)或 (1) 所用温带即得。极限的 $U,B$ 分别为
$$
       D_*^{-(3-2\Delta)}\chi_t,\qquad
                D_*^{-2d_\Phi}\mathcal A(t)^{-2} .
$$
在 $t_1$ 读 (1) 的第三行，导数收敛可由[正隙段混合压强](mixed.md)或 (1) 的统一高导数和实值收敛得到。因 $\chi_t$ 在紧段有正下界，得 (5)。

据[端点两侧幂 (2)](radius.md#结论)，两差各自的粗界为 $C\mu^{k_0}$ 与 $C\mu^\sigma$。若 $u\le c\mu^y$，另有
$$
 \begin{aligned}
  |\chi_t^{-1}-\chi_{t'}^{-1}|
      &\le C \mu^{k_0-y}\,u\log^{5/2}(2/u),\\
  |\mathcal A(t)-\mathcal A(t')|
      &\le C\mu^{3\sigma-2d_\Phi-y} u\log^q(2/u).
 \end{aligned}
$$
第一式沿两点间用 (5)。第二式先对逆平方用 (1) 最后一行再换回，取负二分之一次幂的费用由两端 $\mathcal A\le C\mu^\sigma$ 给 $C\mu^{3\sigma}$。因 $k_0<1<y$ 且 $\sigma<d_\Phi$，分别同粗界取小即得 (4)。第二行在 $3\sigma\ge2d_\Phi+y$ 时直接用上式，无需按 $\mu$ 平衡两项。$u>c\mu^y$ 时粗界就足够。
