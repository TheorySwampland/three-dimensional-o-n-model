# 从同一个真实格点出发的双桥亲和度

**研究推导，待复核。** 使用[一次实际访问](palm.md)的三维最近邻零场铁磁球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、$\limsup_R Rg_R>0$，先取热力学极限。在[相邻层双前缀](twoprefix.md)中改取两条桥的实际起点均为 $0$，保留首出半径 $R/100$ 前的全部步列、时间和到达点，不预付到达点停留。$\mu_R^{(2)},\mu_{2R}^{(2)}$ 仍用同图联合前缀的未归一测度。令 $c_R$ 为[平滑二荷系数](../plateau/drift.md#结论)，$\eta_R=\sqrt{E_R^2+d_R}$，$E_R$ 包含[径向壳尾](prefix.md#结论)，$d_R$ 允许加大固定盒常数。$\sum_j\eta_{2^j}^2<\infty$。

## 结论

取下文定义的反射误差 $\varepsilon_R=o(1)$。任意固定 $0<\delta<1$，有
$$
 \boxed{\quad
    \frac1{c_R}\int
       \left(\sqrt{d\mu_R^{(2)}}-\sqrt{d\mu_{2R}^{(2)}}\right)^2
       \le C_\delta\left(\eta_R^2+
                   \eta_R\varepsilon_R+\eta_R d_R^{(1-\delta)/2}\right).
       \quad}                                                      \tag{1}
$$
因而左边是 $o(\eta_R)$，其平方可和。对各自归一后的概率也有同一上界，因两份总质量均与 $c_R$ 可比，见[固定平滑 (3)](../plateau/drift.md#固定平滑的反射替换)。相较于[固定光滑起窗](annulus.md#结论)，这里的右边还有未证可和的两项。

## 平滑替身及所需反射

取[固定比例起窗](annulus.md)的 $\rho$，此页只把它当作替身。写 $\sigma$ 为 $\rho(i/R)$ 归一后的格点概率，$w_x=R\tau_x\sigma$，令
$$
                    H=z_0^2-c_R z_\sigma^2 .
$$
使用以下两组镜面和非负窗 $v$。

* 在[三种反射平方](twoprefix.md#三种反射平方)中，第 1 种不带 $v$，第 2、3 种带 $v$。第 2 种可以用光滑截断，将 $n\cdot x\le R/4$ 上的端全留，$n\cdot x\ge 0.26R$ 时置零。对应的正测度只会增大。
* 在[两个中心](annulus.md#两个中心的函数)中，$l=\lfloor0.101R\rfloor$ 时不带 $v$，$l=\lfloor0.106R\rfloor$ 时使用 $v=w_y$，其中 $y\in K,\ n\cdot y\le0.1035R$。$K=\{x:0.20R\le |x|\le10R\}$。

令 $\varepsilon_R$ 为以下相应各量的上确界，
$$
             \frac R{c_R}\|H\|_\Theta,\qquad
             \frac{\sqrt R}{c_R}\|H\bar z_v\|_\Theta .
$$
则 $\varepsilon_R\to0$。这是[固定平滑替换 (4)](../plateau/drift.md#固定平滑的反射替换)的证明。具体地，替身只需在极限中为原点附近的径向概率，定标半径 $1/1000$ 已小于这里的全部必要间隙。反射后的高斯配对中，替身的两枚腿都只与支撑外的腿相接，牛顿球平均给出精确替换。$w_y$ 的一致性由沿任意 $y/R$ 收敛子列用同一证明得到。因 $c_R\asymp R b_R$，两份单位对应上述规范。

## 先在一侧保留筛选

对任一 $|a|\le1$，记 $U_a$ 为[两枚活动端](twoprefix.md#三种反射平方)的局部读数。对于非负 $b\le1$ 写
$$
        m_b(x,y)=\frac1{2c_R}
                \langle U_b\bar z_{w_x}\bar z_{w_y}\rangle,
                  \qquad M_b=\max_{x,y\in K}m_b(x,y).
$$
两种有编号接法都计入。$M_b$ 对 $b$ 单调。定义 $L_a$ 为下列各量的上确界，在上述相应面和窗上取，另允许任意前缀读数 $|u|\le |a|$，
$$
           \frac R{c_R}\|U_u\|_\Theta,\qquad
           \frac{\sqrt R}{c_R}\|U_u\bar z_v\|_\Theta .
$$
在固定 $R$ 时有限，由[有界局部读数](prefix.md#前缀是一枚局部带荷读数)即得。下面证明
$$
              L_a^2\le C_\delta\left(
                   M_{|a|^2}+d_R^{1-\delta}+\varepsilon_R^2\right).
                                                                    \tag{2}
$$

先看不带 $v$ 的反射平方。按实际前缀拼接，两端的 $u,\bar u$ 用 $2|xy|\le |x|^2+|y|^2$ 后由反射对称只在本侧留 $b=|u|^2$。另一端不留筛选，两张停止球各自离所有相反端有正距，可以完整拼回。于是
$$
 \begin{aligned}
    \|U_u\|_\Theta^2
      &\le \langle U_b\,\Theta(z_0^2)\rangle\\
      &\le c_R\langle U_b\,\Theta(z_\sigma^2)\rangle
                                  +\|U_b\|_\Theta\|H\|_\Theta .
 \end{aligned}
$$
第一项的镜像中心为 $2ln\in K$，故乘 $R^2/c_R^2$ 后至多 $2M_{|a|^2}$。第二项乘同一系数后至多 $\varepsilon_R L_a$，因 $b\le |a|$。

带 $v$ 时，完全相同的正配对给
$$
 \begin{aligned}
   \|U_u\bar z_v\|_\Theta^2
    &\le\langle U_b\bar z_v\,\Theta(z_0^2\bar z_v)\rangle\\
    &\le c_R\langle U_b\bar z_v\,\Theta(z_\sigma^2\bar z_v)\rangle
                       +\|U_b\bar z_v\|_\Theta\|H\bar z_v\|_\Theta .
 \end{aligned}
$$
这里反射侧的两枚起点都连到该停止球以外，故可以撤去反射侧的停止，即使用了 $z_0^2$ 而非另一个有约束的读数。第二项乘 $R/c_R^2$ 后至多 $\varepsilon_R L_a$。第一项的完整配对乘 $R/c_R$，可读为各指定三桥的质量除以 $c_R$，正表与负表用
$$
        \delta_0,\ \delta_0,\ v^\theta/\sqrt R
                   \quad\text{和}\quad
              \sqrt R\,\sigma^\theta,\ \sqrt R\,\sigma^\theta,\
                                         v/\sqrt R
$$
后**再乘 $R$**。等价地，将负表的每一枚乘 $\sqrt R$，并将与第三根正端连接的那一枚除回 $\sqrt R$。这样两根格点桥各接一枚总权 $O(R)$ 的宏观窗，额外的一条两端都在普通磁单位。用[一次实际访问去掉额外桥 (2)](palm.md#结论)，除过 $c_R$ 的余项至多 $C_\delta d_R^{1-\delta}$。两根格点桥的目标是 $w_{2ln}$ 或 $v$。所列 $v$ 均由 $w_y$ 或 $C R^{-3}\sum_{y\in K}w_y$ 正支配，后者用支撑在 $K$ 内并留出超过 $R/1000$ 的余量。故两桥项除以 $c_R$ 后至多 $C M_{|a|^2}$。取上确界并吸收 $\varepsilon_R L_a$ 即得 (2)。

## 两中心闭合及亲和度

对 $b=|a|^2$ 和 $x\in K^+,y\in K$，其中 $K^+=\{x:0.194R\le|x|\le10.1R\}$，有
$$
                 R^2|\Delta_{\rm lat,x}m_b(x,y)|
                                      \le C\eta_R L_a .
$$
实际只须重复[两中心估计 (3)](annulus.md#两个中心的函数)的两个镜面。两窗同侧时 $U_b$ 的反射范数至多 $c_R L_a/R$，另一侧为 $O(R\eta_R)$。只隔开第一窗时 $U_b\bar z_{w_y}$ 的反射范数至多 $c_R L_a/\sqrt R$，另一侧为 $O(\sqrt R e_R)$。故用[格点平均闭合 (5)](annulus.md#格点平均闭合)依次移动两个中心，
$$
             M_{|a|^2}\le C\mu_R^{(2)}(|a|^2)/c_R+C\eta_R L_a .
$$
代回 (2) 得
$$
        L_a\le C_\delta\left(
           \sqrt{\mu_R^{(2)}(|a|^2)/c_R}
                  +\eta_R+\varepsilon_R+d_R^{(1-\delta)/2}\right).
$$
最后按[终点差的分块](twoprefix.md#终点差的分块)及其两种几何，用 $L_a$ 的定义直接代入各个反射半范数，有
$$
       |\mu_{2R}^{(2)}(a)-\mu_R^{(2)}(a)|/c_R\le C\eta_R L_a .
$$
取 $a$ 为两份密度之差除以和，同零处取零。则左边为两份测度按 $c_R$ 除过的密度差平方除以和的积分 $J$，且 $\mu_R^{(2)}(|a|^2)/c_R\le J$。吸收 $C_\delta\eta_R\sqrt J$，再用亲和度损失至多为 $J$，即得 (1)。
