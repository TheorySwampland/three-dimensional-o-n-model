# 任意整数背景在一座完整盒中保留几乎全部成对读数

**条件推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。记全格轴向二点 $g_s$。假设[非零全格距磁场极限](../normalization.md)，实际只用如下两点。在有限子图中令 $F=Q_s$，$N=|F|$，保留 $Q_{Ls}$ 内全部原边，$L$ 足够大，外部可任意削弱。所有复腿先取单位振幅，以 $C(P)$ 表整数荷矩，$G(z,t)=C(z-t)$。有
$$
             G(z,t)\ge c g_s,\qquad
          \sum_{w\in F}G(z,w)\le C N g_s\qquad (z,t\in F).          \tag{1}
$$
首式由保留完整大盒内的普通桥及[出盒上界](../arm/transfer.md#保留软端占据)，次式由 Ginibre 及轴值正规变化。也可直接对满足 (1) 的任意有限铁磁 XY 图及点集使用以下论证。

令 $P$ 是正荷总数至多 $m$ 的任意中性整数表，$C(P)>0$，写
$$
                       K^P_{xy}=\frac{C(P+x-y)}{C(P)} .
$$
这里 $m$ 固定。$P$ 可碰到 $F$，各腿可重合，不要求 $C(P)$ 有下界。

## 结论

给定 $0<\delta\le1/2$，存在 $E\subseteq F$，$|E|\ge(1-\delta)N$，使
$$
            \boxed{\qquad
               c_{m,\delta}G(z,t)\le K^P_{zt}\le C_{m,\delta}G(z,t)
                            \qquad (z,t\in E).
              \qquad}                                             \tag{2}
$$
这个 $E$ 同时适用于以下全部有序外端 $a,b$，它们也可在 $F$ 内或取任意非负权。用 $f$ 表 $E$ 上均匀概率，暂记 $K=K^P$，则
$$
       \boxed{\begin{aligned}
       K(a,z)&\ge c_{m,\delta} K(a,f),\qquad
       K(z,b)\ge c_{m,\delta} K(f,b) &&(z\in E),\\
       K(a,b)&\ge c_{m,\delta} K(a,f)K(f,b)/g_s .
       \end{aligned}}                                             \tag{3}
$$

## 用一访和二访消去局部权

先在任意占比至少 $1/2$ 且满足 (2) 的 $E$ 上证明 (3)，不预设何种背景。由[任意背景的开迹 (1)](../../switch/background.md#定理)，在 $a\to b$ 的背景开迹上给每个到过的 $z\in E$ 计一次权 $1/K_{zb}$。若 $b$ 在别的连通分量则第二行已平凡；否则 $K_{zb}>0$。一阶矩和二阶矩作 Cauchy 给
$$
     \left(\sum_{z\in E} K_{az}\right)^2
        \le4 K_{ab}\sum_{z\in E}\frac{K_{az}}{K_{zb}}
                                      \sum_{t\in E}K_{zt}.          \tag{4}
$$
若 $b\in E$，分母至少 $c' g_s$，行和至多 $C'|E|g_s$，故 $K_{ab}\gtrsim K(a,f)$。反转方向即在 $-P$ 背景给转置核同一结论。因而对任意 $b$，$K_{zb}\gtrsim K(f,b)$，代回 (4) 得 (3) 第二行。已证的是点态式，对任意非负外端权分别相加即可。

## 每加一对只删少数点

按正荷总数归纳。零背景取 $E=F$ 即可。假设已得 $P$ 的 (2)，损失先取 $\delta/2$。增加一对 $a-b$，要求 $C(P+a-b)>0$。记 $K'=K^{P+a-b}$。由[四腿换向 (8)](../../embedding/association/harmonic-row.md#加入任意多其它偶极)，
$$
             |K'_{zt}-K_{zt}|
                        \le K_{zb}K_{at}/K_{ab}.
$$
于是有比逐点裁剪更早的一步
$$
       \boxed{\qquad
         \sum_{z,t\in E} f_z f_t |K'_{zt}-K_{zt}|
                        \le C_{m,\delta} g_s .
            \qquad}                                                \tag{5}
$$
这就是 (3) 第二行，且 (5) 对全部可添加的偶极同时成立，$E$ 不用跟着偶极变。

在 $E$ 中再删去 $K_{zb}>4 K(f,b)/\delta$ 或 $K_{az}>4K(a,f)/\delta$ 的点，损失至多 $\delta N/2$。余下点两两有 $K'_{zt}\le K_{zt}+C'_{m,\delta}g_s\lesssim_{m,\delta}G(z,t)$。同一上界也适用于转置项。由[任意整数荷的乘积下界](../../infrared/charged.md#证明)，$K'_{zt}K'_{tz}\ge G(z,t)^2$，同时得到下界。若图不连通，只需将整数荷表在每个正边分量内拆成偶极，所有中间表的矩均严格正，归纳完成。

特别，当不删点而只要求平均上界时，从零背景出发加**一对**任意端已由 (5) 得
$$
              \sum_{z,t\in F} C(a-b+z-t)
                        \lesssim N^2 g_s G(a,b).
$$
不要求 $a,b$ 在盒内，且保留外部原图的实际传递值。对多对背景，(5) 暂时留在前一步的好集上。
