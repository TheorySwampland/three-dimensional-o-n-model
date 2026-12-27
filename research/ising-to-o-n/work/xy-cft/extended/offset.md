# 把时间偏移也列为真实坐标可去掉横向的纯二次误差

**研究推导，待复核。** 接[全表方程](flow.md)和[速度的表内读法](transverse.md)。仍取三维临界自由 XY 的任意不动磁聚点 $P$。在每张实际图外多列一个实数 $u$，读同一条原格访问中的时刻 $t+u$。只在实际估计里使用不同 $u$ 的共同关系。独立变量的全纯映射始终只用 $u=0$ 的表作为输入。

## 结论

令 $\mathcal L=L(\mathcal D)+|u|$。将[真实截断](network.md#带算子范数的表空间)改为
$$
     \mathbf Z_t(\mathcal D,u)=
       \chi\big(\mathcal L/(\epsilon_0 M)\big) Z_{t+u}(\mathcal D),
           \qquad M=m_I(t).
$$
空图始终为一，$Z$ 右边在截断内用未另截断的实际表。$\mathbf X_\eta$ 的权为 $W_\eta(\mathcal D)e^{\eta |u|}$，$\Pi$ 对每个 $u$ 逐份平均。取 $0<\eta_a<\eta_b<\eta_c<\eta_*$，其中 $\eta_a$ 对 $\eta_b$ 充分小。记
$$
      \Delta(t)=\|(1-\Pi)\mathbf Z_t\|_{\eta_a},\quad
                      Z=\mathbf Z_t(\cdot,0),\quad Z_\parallel=\Pi Z .
$$
在完整带表和几何常数选定后，可取某个 $\lambda_1>0$，再选足够小的速度包络指数 $\nu>0$，记 $\Omega_1(t)=e^{-\lambda_1 M}$。$\Omega_1$ 可小于 $\sigma(t)$ 的任意预先指定的固定次幂。则
$$
 \boxed{\begin{aligned}
   |P_{\rm x}v(t)|&\le C(\Delta(t)+\Omega_1(t)),\\
   |P_{\rm x}v'(t)+\mathfrak B_3(Z_\parallel)P_{\rm x}v(t)|
                                     &\le C(a(t)\Delta(t)+\Omega_1(t)),\\
 \left\|(1-\Pi)\mathbf Z_t'
       -\mathbf V(Z_\parallel)P_{\rm x}v(t)\right\|_{\eta_c}
                                     &\le C(a(t)\Delta(t)+\Omega_1(t)).
 \end{aligned}}                                                       \tag{1}
$$
$\mathbf V$ 是下文的固定间距全纯映射。它在输出 $u=0$ 上正是[同表折回的读法](flow.md#不改原表的另一种时间读法)。因此在未改动的实际表 $Z$ 上，也能以 $\Delta$ 作距离得到最后一式。$\Delta$ 仅含真实同格的各倍率读数，在趋于 $P$ 的时刻列上只须各固定偏移读数趋于中性即可趋零，由复杂度及时间的共同指数尾。在 $\Delta\ll a$ 时 (1) 不再另付 $a^2$。

## 偏移后的全纯映射

对 $Z$ 位于基点的 $X_{\eta_b}$ 小球，定义
$$
       (\mathbf V(Z)w)(\mathcal D,u)
              =\sum_s H_s(Z;\mathcal D)
                             e^{-(u+s)\mathfrak B_3(Z)}w ,
                                                                    \tag{2}
$$
其中 $H_s$ 为[一次插入 (2)](insertion.md#结论)的行。预取矩阵小量门槛 $\kappa$ 使 $\|\mathfrak B_3\|\le\kappa$，$\kappa$ 对 $\eta_c-\eta_b$ 充分小。(2) 的 $\mathbf X_{\eta_c}$ 上盖于是由同一时间权式给出。该式与 (1) 的第一条表方程同时适用。确切地，不要求去掉 $a^2$ 时有
$$
     \|\mathbf Z_t'-\mathbf V(Z)v(t)\|_{\eta_c}\le C a(t)^2
$$
由[冻结矩阵式 (4)](flow.md#不改原表的另一种时间读法)中将 $s$ 换为 $s+u$ 及[实际表的连续性](identity.md#大图与各片的求和)即可。一级损失的全纯映射也可取 $(\mathbf U(\mathbf Z)w)(\mathcal D,u)=(\mathcal U(Z)w)(\mathcal D)$。只须将[原来的修正](flow.md#同一张表上的时间位移)中的积分上限改为 $t+s+u$，$e^{\zeta |u|}$ 用输出权吸收。解析系数中不出现多个分裂图各自付 $e^{\eta |u|}$ 的乘积。

## 先保留各因子的真实时刻

为去掉横向的纯二次误差，先回到冻结数值以前的公式。具体取 $\mathcal L\le\epsilon_3 M$，保留新增长度总和 $n\le\epsilon_2 M$， $\epsilon_3\ll\epsilon_2\ll\epsilon_0$，同[接触的截断](green.md#向两端求和)。此时有
$$
               \partial_t\mathbf Z_t(\mathcal D,u)
                  =\sum_\iota H_\iota^{\rm act}
                      v(t+u+s_\iota)+O(e^{-c M+C\mathcal L}).       \tag{3}
$$
$\iota$ 含所用切口、层数、位置和其它有限选择；仍约定求和包括积分。$H_\iota^{\rm act}$ 的规则是[完整一次插入](insertion.md#先处理一张没有标记的图)中每个求值和每个矩阵都保留各自的真实时刻，尤其不以基点或当前表代替：
* [接触的两向公式 (3)–(5)](green.md#向两端求和)是有限截断前的精确递推。把新源改为单个速度的误差只付 $\omega$。真实 $T_h$ 的积、$l_{h|d}$、模板换单位和壳的相减都不需取一次近似。
* [普通矩恒等式 (3)](identity.md#普通分离矩)的误差已是指数小量。它对有限批定标测试也成立，可以在同一真实时刻准确解出 $A_d^0$，除这些指数尾外只剩速度的线性项。其逆矩阵取真实值。
* 真实原图切口只用乘法和求逆微分。切分后的新表、$C_w$ 及其逆均保留准确时刻；对新点缩小标号与中心化恢复只付[整份单位等式](identity.md#普通分离矩)和[均值尾 (5)](insertion.md#体积项)。若某一实际局部图需平移或缩到标准位置，读它自己的绝对时间。整格插值差吸收到同一指数尾。

故 (3) 在冻结之前没有误差 $a^2$。其全部实际表因子的时间偏移 $h$ 满足
$$
                |h|\le C(\mathcal L+n),\qquad
            L(\mathcal D')+|h|\le C(\mathcal L+n)
$$
对每个新图 $\mathcal D'$。因此这些图在 $\mathbf Z_t$ 中均在未截断区。对于 $\mathcal L>\epsilon_3 M$，保留的目标范数允许直接用[真实导数上盖](identity.md#大图与各片的求和)和 (2) 将左、右两项各以 $C e^{-c' M}$ 估去，含截断导数。新增链及越过时段的未保留尾同样成立。$\nu$ 对各次指数余量可预先充分小。

## 先去掉全部非中性输入

对 (3) 中每次取值的真实普通图或带标记图，改用其在**同一真实时刻**的 $\Pi$ 投影，所得行记为 $H_\iota^\parallel$。每一项实际差至多
$$
         \Delta(t) W_{\eta_a}(\mathcal D') e^{\eta_a |h|}.
$$
这里指一张独立表的差，不把一个长链上的所有因子全展开。矩阵及逆矩阵的差由有界双侧逆给出。增长的矩阵乘积逐项望远镜，一次只换一个位置，因而只多付一次时间权；其它所有位置的矩阵范数仍按原来近单位的上盖。换标记的固定元数模板也是同样的做法。由[新增链几何和 (6)](green.md#直接成为图表的全纯系数)及[体积项](insertion.md#体积项)，合并每个 $n$ 上的各项，有
$$
 \sum_{\iota:\,n}
       \|H_\iota^{\rm act}-H_\iota^\parallel\|
  \le C(1+\mathcal L+n)^k
           B^{-\delta n} W_0(\mathcal D)
                  \exp(C\eta_a(\mathcal L+n))\Delta(t).             \tag{4}
$$
$W_0$ 是完整表权取 $\eta=0$，$\delta$ 是链收缩余量。确实有限分裂片的总 $L$ 至多 $L+C(1+n)$；每个被换的矩阵只在固定复杂度上读。未换的大图均可用强于 $W_0$ 的真实上盖，取中性投影亦然。$\eta_a$ 取得充分小使 $C\eta_a$ 可以同时按几何和及 $\eta_b$ 吸收。乘 $|v(t+u+s_\iota)|\le C e^{C\nu(\mathcal L+n)}a(t)$ 后，(4) 在目标范数只付 $C a(t)\Delta(t)$。

此时每个输入表都中性，但时刻可全不相同。逐项的荷守恒只用各张表自身中性，故[分荷 (4)](insertion.md#结论)仍可用，给
$$
       (1-\Pi)H_\iota^\parallel=H_\iota^\parallel P_{\rm x}.
$$
于是可以只保留各偏移速度的非磁部分。

## 最后才冻结系数和速度

由[速度的同表读法 (1)–(3)](transverse.md#有限表中的全纯函数)，在 (3) 所用任一偏移 $h$ 及其与零之间都有
$$
 \begin{aligned}
  |P_{\rm x}v(t+h)|+\|\mathfrak B_3(Z_{t+h}^0)^{\rm off}\|
         &\le C e^{\eta_a|h|}\Delta(t)+C e^{-c M},\\
  \|\mathfrak B_3(Z_{t+h}^0)-\mathfrak B_3(Z_\parallel)\|
         &\le C(\Delta(t)+|h|e^{\nu|h|}a(t)).
 \end{aligned}
$$
首行的固定测试在增广表的截断内；次行用[表差 (6)](identity.md#大图与各片的求和)。 (1) 的前两行已经由此在零偏移处成立。按冻结的中性矩阵作常数变易，得
$$
   \left|P_{\rm x}v(t+h)-
      e^{-h\mathfrak B_3(Z_\parallel)}P_{\rm x}v(t)\right|
    \le C(1+|h|)^2 e^{(\kappa+\nu+\eta_a)|h|}
                              (a(t)\Delta(t)+e^{-c M}).
$$
其中同端的矩阵差 $C\Delta(t)$ 可乘 $|v(t+h)|\le C e^{\nu |h|}a(t)$，其余变动乘首行。再将每份 $H_\iota^\parallel$ 改成在 $Z_\parallel$ 统一取值的行。这个改动按 (4) 的同一望远镜证明，只把 $\Delta(t)$ 的位置换成 $C(1+\mathcal L+n)e^{C\nu(\mathcal L+n)}a(t)$，因为此时比较的是**两张中性投影后的实表**，用[真实表的时间变化](identity.md#大图与各片的求和)。乘回非磁速度上盖，再用共同指数余量求和，得到 (1) 末式。

上述全部指数尾在缩小 $\epsilon_3$ 并按目标权求和以后都可用同一 $C\Omega_1$ 控制。$\lambda_1$ 使用的是固定几何、空间间距及 $\lambda$，故仍可最后另取 $\nu$。没有将 $O(a^2)$ 相对非磁距离除小；这里的主要改动是直到取完中性投影才冻结不同位置的矩阵。
