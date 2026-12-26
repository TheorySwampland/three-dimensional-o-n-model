# 大四次系数时所有磁荷的共同对数主项

**研究推导，待复核。** 取[二维经典涡旋能量](classical.md#连续的变分数)。用局部扩球并在空间分割中计总环量。目标是对全部整数荷统一，因此容许荷数远大于 $\sqrt\kappa$，不会把整个平面的初始半径总和当成小量。

## 结论

对充分大 $\kappa$ 和所有 $b\ne0$，
$$
       \boxed{\qquad
       \pi\log\sqrt\kappa-C\log\log\kappa
            \ \le\ E_b/|b|\ \le\ \pi\log\sqrt\kappa+C .
             \qquad}                                               \tag{1}
$$
$C$ 绝对。故对 GG 零质量平方增量的点单极，
$$
       \lim_{\kappa\to\infty}\limsup_{e\downarrow0}
         \sup_{b\ge1}
          \left|\frac{e^2m_b(0)}{\pi b\log\sqrt\kappa}-1\right|=0 .
                                                                    \tag{2}
$$
由[弱电荷的统一主项](vortex.md#结论)即可，每个 $\kappa$ 仍先取其容许的 $d$。此处先去格距再弱电荷，最后才让四次系数增大。每单位荷斜率和物理恒源平台的对应式也成立。不由此精度断言任意大但固定的 $\kappa$ 有 $E_b=bE_1$。

## 上界和局部计数

单荷试探取 $z=f(\rho)e^{-i\theta}$、$A=a(\rho)d\theta$。令 $a=\min(\rho^2,1)$，$f=\min(\sqrt\kappa\,\rho,1)$，可作任意小的光滑近似。内半径 $\kappa^{-1/2}$ 以内能量有界，外面到半径一为止，角能至多 $\pi\int_{\kappa^{-1/2}}^1 d\rho/\rho$，其它项有界。由次可加性得 (1) 上界。

下界固定一份光滑试探，模长投影到闭单位盘，记 $z=\rho e^{i\theta}$，$B=(dA)_{12}$。$\theta$ 只在非零处局部使用。设
$$
          e_0(x)=\tfrac12|D_Az|^2+\kappa(1-\rho^2)^2+\tfrac12 B^2,
       \qquad \mathcal I=\int e_0,\qquad
        j=\operatorname{Im}(\bar z D_Az),\qquad v=B-dj .
$$
$\int v=2\pi b$。后面用二维面和其密度的同一记号。取固定平滑非负分割 $\sum_i\chi_i=1$，各 $\chi_i$ 由同一函数沿整数格平移，支在以 $i$ 为心的边长四的方盒，梯度一致有界。记 $Q_i$ 为同心边长十六的方盒，$\mathcal I_i=\int_{Q_i}e_0$。置
$$
           L=\log\kappa,\qquad \delta=L^{-1},\qquad
          H=L^6,\quad r_*=L^{-5},\qquad P=\sqrt\kappa/L^{14}.
$$
令 $\mathcal I_i>H$ 的下标为坏。坏区各份的总贡献满足
$$
             \sum_{i\ {\rm 坏}}\left|\int\chi_i v\right|
                  \le C\sum_{i\ {\rm 坏}}\sqrt{\mathcal I_i}
                  \le C\mathcal I/\sqrt H .                        \tag{3}
$$
这是直接把导数移到 $\chi_i$，用 $|j|\le|D_A z|$ 及固定重叠。这个估计避免了在局部能量很大时强求总半径小。

## 低能盒内的初始圆盘

固定 $\mathcal I_i\le H$ 的一盒。在同心半边长四至六之间，选一正方形使周界能量积分至多 $C\mathcal I_i$。界上必处处有 $\rho>1-\delta$。否则，或整条边界上 $\rho\le1-\delta/2$，势能积分至少 $c\kappa\delta^2$；或有一段从 $1-\delta$ 到 $1-\delta/2$，用
$$
       \tfrac12|\partial_s\rho|^2+\kappa(1-\rho^2)^2
                             \ge\sqrt{2\kappa}\,|\partial_s\rho|(1-\rho^2)
$$
周界能量至少 $c\sqrt\kappa\delta^2$。均不可能。

在此正方形内用同一不等式和等位线长度公式，在 $1-3\delta$ 至 $1-2\delta$ 选一正则值 $a$，使
$$
        \operatorname{length}\{\rho=a\}
                   \le C\mathcal I_i/(\sqrt\kappa\delta^2).
$$
这些值避开了投影的折角，也远离标量零点。每个 $\{\rho<a\}$ 的连通分量由其外边界环围住，可以用半径至多环长的一枚闭圆盘使其闭包严格在内部。各环光滑且数目有限。把相交或相切圆盘用一枚半径为两半径和的圆盘覆盖，反复至互离。每份新圆盘的中心可取在两中心的线段上。初始总半径 $r_i^0$ 至多 $C\mathcal I_i/(\sqrt\kappa\delta^2)$。

## 扩球和权重

令每枚圆盘的半径以 $u$ 为对数时间，按自身半径的速度增长，相遇即如上合并。取 $0\le u\le\log P$。总半径在任一时刻满足
$$
                 r_i(u)=e^u r_i^0
                     \le C\mathcal I_i L^{-12}
                     \le r_* \mathcal I_i/H                         \tag{4}
$$
对充分大 $L$ 成立。若无初始圆盘，以下涉及其和皆取零。选终止时间 $U\in[\log P-1,\log P]$，避开合并时刻，使终止圆盘中整份位于所选正方形内部的那些球满足
$$
            \sum_{D} r_D\int_{\partial D} e_0\le C\mathcal I_i .
                                                                    \tag{5}
$$
确实以 $u$ 积分，扫过的环带互不重叠，且都在 $Q_i$ 中。靠近方形外边而不能保证边界上模长的圆盘，在以后与 $\chi_i$ 相关的估计中均可忽略。凡与 $\operatorname{supp}\chi_i$ 相交的终止圆盘，由 (4) 都严格在所选正方形内，全部祖先亦然。

对一枚这样的终止圆盘 $D$，记
$$
                 d_D=-\frac{1}{2\pi}\oint_{\partial D} d\theta .
$$
它的祖先在每个较早时刻的度数和均为 $d_D$，因为所有低模长点从开始就严格包在盘内，合并前后由相位的度数加法相连。在相应的任一祖先盘 $D'$ 的边界，$\rho\ge1-3\delta$。记 $p=d\theta+A$，则 $\oint p=-2\pi d_{D'}+\int_{D'} B$。磁通项至多 $C r_*\sqrt H=O(L^{-2})$。对非零整数 $d_{D'}$，由 Cauchy–Schwarz，
$$
           r_{D'}\int_{\partial D'}e_0
                   \ge\pi(1-C/L)|d_{D'}|.
$$
零度数时同式平凡。对 $u$ 积分并取各终止圆盘的 $\inf_D\chi_i$ 作权，得到
$$
  \begin{aligned}
      \int\chi_i e_0
         &\ge \pi(1-C/L)U\sum_D |d_D|\inf_D\chi_i ,\\
      \mathcal I_i
         &\ge \pi(1-C/L)U\sum_D |d_D| .
  \end{aligned}                                                      \tag{6}
$$
这里及以下和只需取触及 $\chi_i$ 支撑的终止圆盘，未触及的可补零权。由第二式和固定梯度界，第一式的 $\inf_D\chi_i$ 换成中心值 $\chi_i(x_D)$，右边至多增加 $C r_*\mathcal I_i$。

## 在同一份分割中读总荷

对好盒有
$$
     \left|\int\chi_i v-
               2\pi\sum_D\chi_i(x_D)d_D\right|
              \le C(\kappa^{-1/2}+r_*)\mathcal I_i .               \tag{7}
$$
先写 $\int\chi_i v=\int\chi_i B+\int d\chi_i\wedge j$。在终止圆盘外、$\chi_i$ 有关的区域，$j=\rho^2p$，$\rho\ge1-3\delta$。以 $p$ 替换 $j$，由势能及动能的 Cauchy–Schwarz 只付 $C\mathcal I_i/\sqrt\kappa$。在外区 $dp=B$，故余下的外部积分等于 $-\sum_D\oint_{\partial D}\chi_i p$。盘内保留 $\int_D\chi_i B$，舍去 $d\chi_i\wedge j$ 的代价至多 $C r_i(U)\sqrt{\mathcal I_i}$，把盘内的 $\chi_i B$ 换成中心权代价更小。周界上用 (5)，
$$
    \sum_D\left|\oint_{\partial D}
                      (\chi_i-\chi_i(x_D))p\right|
          \le C\sum_D r_D
                           \left(r_D\int_{\partial D}e_0\right)^{1/2}
          \le C r_i(U)\sqrt{\mathcal I_i}.
$$
由 (4) 这两项至多 $C r_*\mathcal I_i$，包括能量很小的盒。盘内磁通与周界 $p$ 的常权部分相消后只留整数，给 (7)。

将 (7) 对好盒求和，合上 (3)，并对 (6) 用共同的 $U\ge\log P-1$，得
$$
     2\pi |b|\le
          \frac{2(1+C/L)}{\log P-1}(1+C r_*)\mathcal I
                   + C(L^{-3}+\kappa^{-1/2}+r_*)\mathcal I .
$$
因为 $\log P=\log\sqrt\kappa-14\log L$，移项得到 (1)。所有估计只用有界重叠和每个好盒的能量上限，没有把荷数当成固定常数。
