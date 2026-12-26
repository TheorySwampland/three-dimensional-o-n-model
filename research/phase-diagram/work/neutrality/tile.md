# 零场棋盘直接给全部有限分量的三次对数界

**研究推导，待复核。** 三维最近邻铁磁单位球面，任意固定有限 $N\ge2$，$\beta\in\mathcal D_N$。用[体压强](plateau.md)的记号，$g(\mu)$ 为一个内部平面沿第一格轴的化学势体增压，$e=g^*$。对充分小的非零参数，在正紧逆温区间上一致有
$$
 \boxed{\qquad
    g(\mu)\gtrsim\frac{|\mu|^3}{\log^2(1/|\mu|)},\qquad
    e(v)\lesssim |v|^{3/2}\log(1/|v|).
       \qquad}                                                       \tag{1}
$$
不要求无磁化或发散集连通。这将 [XY 的同阶估计](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)推广到一般有限分量。这里用**零场真实自旋**对局部振幅读数作棋盘比较，允许每盒只以逆幂概率出现较大的传荷。这样略去[双反射](passage.md)中的尺度选取和轴比损失。未用振幅的 FKG，亦未对有化学势的图作空间反射正性假设。

## 一张表上的小盒

设 $Q_L=[-L,L]^3\cap\mathbb Z^3$，$s=2L+1$。固定 $L$，在边长 $n=2^k s$ 的周期立方体取零场期望 $\mathbb E_n$。用 $r_x=\sqrt{(s_x^1)^2+(s_x^2)^2}$，给定平面外分量后角度是耦合 $J_{xy}=\beta r_x r_y$ 的铁磁 XY。写
$$
     T_U(x,y)=r_xr_y\langle\cos(\theta_x-\theta_y)\rangle_{J|U}
$$
为诱导图的自由读数，$T$ 用整张条件角图。在 $Q_L$ 取非负函数
$$
          F=\max_{|y_1|=L,\ y\in Q_L} T_{Q_L}(0,y) .
$$
它只依赖盒内真实自旋的平面半径，且关于各坐标中面反射不变。则
$$
              \liminf_{k\to\infty}\mathbb E_n F\gtrsim L^{-4}.
                                                                    \tag{2}
$$
事实上，[角图切面式 (4)](passage.md#真实振幅表中有一对端点)取 $U=Q_L,\ x=0,\ y=2L e_1$，右侧的整图因子至多一，于是
$$
         T(0,2L e_1)
             \le C L^2\max_{z\in\partial Q_L} T_{Q_L}(0,z).
$$
这里用的是 [XY 首次越界 (6)](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)，适用于任意非负角耦合。取零场平均，右侧至多 $3C L^2\mathbb E_n F$，因三组面同分布。左侧平均为原点积的 $2/N$ 倍。由[周期发散判据](../../../ising-to-o-n/work/phase-diagram/susceptibility.md)和[轴下界 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，取极限后至少为 $c L^{-2}$，得到 (2)。

## 先作条件角比较，再作零场棋盘

用这些立方体平铺环面，写 $F_U$ 为相应读数，$M=(n/s)^3$。则
$$
           \mathbb E_n\prod_{U}F_U\ \ge\ (\mathbb E_n F)^M .
                                                                    \tag{3}
$$
确实，从一盒开始，把当前的长方体排列在某一侧面向外镜射一份，直至铺满。当前排列在反射半环内，法向长度未超过 $n/2$，镜面经过格键中点。取当前乘积为 $H$，零场空间反射正性给 $\mathbb E_n(H\theta H)\ge(\mathbb E_n H)^2$。镜像乘积仍是一份份相同的 $F_U$。对三方向各作 $k$ 次即得 (3)。

令 $Z_n(\mu,h)$ 为在第一格轴正向边施加纯虚偏移 $-\mathrm i\mu$ 且有实场 $h s^1$ 的配分，$h>0$。按平面外记录固定表，条件角配分用下标 $r$。因无偏移下加场配分不减，及[纯虚偏移增压的逐边比较 (2)](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，有
$$
    \frac{Z_{r}(\mu,h)}{Z_{r}(0,0)}
       \ge \frac{Z_{r}(\mu,h)}{Z_{r}(0,h)}
       \ge \prod_U\frac{Z_{r,U}(\mu,h)}{Z_{r,U}(0,h)} .
$$
场腿接到公共零角点即可使用该比较，删掉盒间的普通键后各盒按固定零角分解。盒中偏移为梯度，角 Fourier 展开的荷守恒将其作用移到场腿。在分子中保留中心与实现 $F_U$ 的端点各一枚异号场腿，选增长方向。两端的第一坐标差绝对值为 $L$，故
$$
        \frac{Z_{r,U}(\mu,h)}{Z_{r,U}(0,h)}
            \ \ge\  e^{-h s^3}\frac{h^2}4 e^{|\mu|L} F_U.
$$
对零场平面外记录取平均时，左侧整体条件比的平均即原模型的配分比。用 (3)，得
$$
   \frac1{n^3}\log\frac{Z_n(\mu,h)}{Z_n(0,0)}
       \ \ge\ \frac{|\mu|L+2\log h-\log4+\log\mathbb E_n F}{s^3}-h .
                                                                    \tag{4}
$$

## 读出体增压

每层转移在总整数荷 $q$ 上只乘 $e^{\mu q}$，实场层乘子的范数至多 $e^{n^2 h}$。按[整数荷转移及截面极限](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)，(4) 左侧的上极限至多 $g(\mu)+h$。具体地，乘积迹留一步用迹范数，其余步用算子范数，所留一步的迹范数与算子范数之比至多 $e^{C n^2}$，由对角核和无场真空测试即可。零场分母保留首值。

取 $h=s^{-3}$，由 (2)、(4) 有
$$
              s^3 g(\mu)\ge |\mu| L-10\log L-C .
                                                                    \tag{5}
$$
令 $L=\lceil 30|\mu|^{-1}\log(1/|\mu|)\rceil$ 即得 (1) 首式。对小 $v$，有正贡献的 $\mu$ 必趋零，并满足 $|\mu|\lesssim\sqrt{|v|}\log(1/|v|)$，因此共轭给第二式。这里还未得到 $g(\mu)\gtrsim \mu^2$。
