# 圆盘选择中的共终上界

三维零场自由 XY 在 $\beta_\chi$ 的原格推导，均待复核。目标是[快速缩角 (3)](../selection/disk.md#只需一列受控半径)的第二项。这里不以磁场全格距收敛为前提。

| 编号 | 结论 | 主要依赖与范围 |
|---|---|---|
| C1 | [交替凸凹条带](strip.md)的熵率不超过直条带的极限率乘每单位投影长的图长 | [半圆盘和角积分](../modular/trapezoid.md)、条件熵单调性及弱单调性 |
| C2 | [相切盘](board.md)的扣周长熵由一只圆盘对一行分离圆盘的互信息上盖 | C1、[两张稀疏网格](../../ising-ii/area.md#两张稀疏网格)、平均方形的次面积熵 |
| C3 | [一次加倍](trace.md)在同一边长给完整的立方压强余项及单个绕数原子判据 | [横向双盖](../../ising-ii/winding.md)、[曲率和绕数](../charge/mean.md)。一次加倍式只需逐轴正转移 |
| C4 | [单一尺度的共终上界](scale.md)只付一只立方体的压强余项 | C2、C3、[热隙坐标](../action/direct.md)。还需一列有界压强余项或等价输入 |
| C5 | [扣去交叉行的三方上界](credit.md) $D_*(R)\le2J(R)-\mathcal T(R)\le I_3(B:L:U)$，其中 $L,U$ 是两条正交盘射线 | C1、C2、[整个外部的次一次幂代价](../modular/mean.md)。未控有号冗余的正部 |
| C6 | [横向反射缝](field.md)将共终压强改成齐次正场 $Q=n^3h M(h)$ 下三只周期盒的无奇绕 FK 概率，保留撤场费用 $Q$ | C3、[振幅格条件](../../switch/observation.md#振幅的偏序)、[有场反射缝](../../walsh/finite/route/torus.md) |
| C7 | [发散剂量和小片](patch.md)在 $Q=\Pi_n/2\to\infty$ 时，三只周期盒磁化均可比全格，其中一只任意投影在自然片至对面有失败概率 $\le\exp(-cQ^{1/3})$ | C6、[Ward 求和和纵横比较](../../lee/partner.md)。仍需排除这种小片远臂 |
| C8 | [两段间磁二点的平方和](square.md)由 $C\chi_h^2 A_{n/4}$ 支付，使用同一周期盒的横向磁化率 $\chi_h$，允许任意齐次纵场 | C6、[纵横比较](../../lee/partner.md)、实转移幂的迹及相对熵 |
| C9 | [短的奇绕圈段](fast.md)在无界压强纪录上以固定正概率同时出现至少 $c A_n$ 条，时间宽度 $n/4$ 内原始访问次数各至多 $C\chi_h$ | C7、C8、[有场稀释](../../walsh/finite/route/thinning.md)、[两片访问](../../walsh/finite/mass.md)。未能排除这样的线族 |
| C10 | [整块联合位移](shift.md)和[加边检验](gain.md)将 C8 中的压强损失降至 $O(A^{1-\delta})$，其中 $A=1+\Pi_{n/1024}$，$Vhm\lesssim A$。零场同样成立 | C6、C8、[面对角热迹](../../uniform-phase-diagram/cylinder/heat.md#四面对角周期)、[横核边导数](../../large-charge/derivative.md) |
| C11 | [严格短的奇绕闭圈段](light.md)将 C9 的原始访问数上界降至 $C\chi_h A_n^{-\epsilon}$，仍有至少 $cA_n$ 条。零场也可取 $C\chi_0 A_n^{-\epsilon}$ | C9、C10、[指定两条腿](../arm/pairing.md#一次有号的横场检验)。只用闭圈才能去掉开路背景 |
