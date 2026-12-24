# 磁化率加权的二阶与三阶时间矩

研究推导，待复核。取三维最近邻铁磁 XY 的高温侧 $\beta\uparrow\beta_\chi$。沿用[易轴定量下界](segment.md)的
$$
       \chi=\sum_b G(o,b),\qquad B=\tfrac12\sum_{v,b}c(2v-o-b),
       \qquad D=\sum_v G(o,v)^2 .
$$
本页 $W_{ib}$ 专指全格无场各向同性普通链，质量 $G(i,b)$，$L$ 是全程实际时间，含终点。写
$$
       M_j=\sum_b W_{ob}(L^j/j!),\qquad M_0=\chi,\quad M_1=B .
$$
这里不对初始余半径取上确界。

## 结论

$$
           \boxed{\quad B/(\chi D)\to\infty,\qquad
              M_2/B^{3/2}\to0,\qquad M_3/B^2\to0 .\quad}           \tag{1}
$$
[每隔一枚标记切开](segment.md#任意余图上的时间矩)只给 $M_2\le\chi B$ 及 $M_3\le B^2$。进一步，对任意固定 $0<c_0<1$，
$$
     \boxed{\quad
      \sum_b W_{ob}(e^{u L})=\chi+uB+o(uB)
                  \qquad(0<u\le c_0/\sqrt B).
     \quad}                                                        \tag{2}
$$
于是该窗内纵横零场自由二点分别在 $\ell^1$ 中距 $G/2$ 都是 $o(\chi)$。与[正场比较](onset.md#正场中的比较)的 $u\chi=O(1)$ 相比，此处允许 $u\chi$ 发散。尚未由此得到 $a_c(\beta,1)\sqrt B\to\infty$。

## 一阶时间超过磁化率半径

令 $R$ 是 $\sum_{Q_R}G\ge\chi/2$ 的最小整数，故 $R\to\infty$。由[滑动红外界](../../../ising-to-o-n/work/infrared/scale.md)，$\chi\le C R^2$，$D\le C R$。后一式在内盒用 $C/(1+|x|_\infty)$，盒外用它乘一次完整行和。

按[普通开迹的统一指数亚弹道](../disorder/bend.md)，对任何固定 $A>0$，在 $|b|_\infty\ge R$ 且步数小于 $A R$ 的部分，未归一总权趋零。事实上每条这样的链有至少 $R$ 步，且端距与步数之比至少 $1/A$。故在 $\chi$ 归一的链中，至少 $1/2-o(1)$ 的概率有不少于 $AR$ 步。给定一条步列，在顶点 $v$ 的访问数为 $k_v$，条件时间在不带真空配分比时，$T_v$ 的密度为 $k_v T_v^{k_v-1}$。给定其它点的时间，真空比的变化幅度有统一因子界，只改动 $v$ 的入射键。故 $\mathbb E T_v\ge c$ 对访问点成立。这一步按不同访问点计，尚需控制重复访问。

对有 $n$ 步的给定顶点串，未归一权至多为 $(\beta/2)^n\prod_v (k_v!)^{-1}$，因为真空配分比至多为一。若不同访问点至多为 $\delta n$，则用 $k!\ge(k/e)^k$ 和凸性，右侧至多为 $(\beta/2)^n(e\delta)^{n+1}$。每步至多六种方向，取 $\delta>0$ 充分小即得这部分总权有一致指数尾。因而 $B/\chi\ge c' A R$ 对各固定 $A$ 和充分大的 $R$ 成立，证明 (1) 第一式。若先假设 $\beta_\chi<\beta_c$，也可只用不同访问点数至少为端距及[内壳求和](../../../ising-to-o-n/work/os/temperature.md#结论)给 $D=o(R)$，无需亚弹道。

## 给三点和中的一枚普通端留窗

对固定根 $i$，在全格取概率
$$
        \nu_i(v,b)=\frac{c(2v-i-b)}{2B}
$$
并在给定 $(v,b)$ 后取归一的第一份有向流，荷为 $i+b-2v$。则其混合律在固定窗依总变差趋于 $\beta_\chi$ 的普通单源 $\mathcal Q_i$。

为证明这件事，置 $P=b-v$，另取一份独立的归一 $P$ 流。读差方向，即第一份与反向第二份的合并，净荷 $i-v$。简记
$$
              K_{xy}^P=c(P+x-y)/G(b,v).
$$
对每个固定 $\nu_i$，$v,b$ 都趋出固定窗，且这些 $K_{xy}^P$ 在固定位置依概率趋于 $\beta_\chi$ 的普通点积 $G_*(x,y)$。确实 $c(2v-i-b)\le G(i,v)G(b,v)$，故 $v$ 或 $b$ 落在固定窗内时分别至多付 $C\chi/B$ 或 $CD/B$ 的概率。由[带背景的一对改动 (3)](../../../ising-to-o-n/work/xy-threshold/power-window.md#两种开迹比较)，
$$
 \mathbb E_{\nu_i}|K^P_{xy}-G(x,y)|
       \le \frac1{2B}\sum_{v,b}
            G(i,v)G(b,v)\frac{G(b,y)G(x,v)}{G(b,v)}
       \le \frac{\chi D}{2B}\longrightarrow0 .
$$
更一般地对每个固定中性 $U$，$c(P+U)/G(b,v)$ 也依概率趋于原模型在 $\beta_\chi$ 的 $c_*(U)$。用[两团中性分离的逐腿交换](../../../ising-to-o-n/work/xy-threshold/separation.md#固定局部更改下的短程项)即可，误差由有限多个 $G(b,y)G(x,v)/G(b,v)$ 控制。具体地，在 $P+U$ 与真空两份流的差向上，若 $b$ 腿直达 $v$ 腿，则反转后落在 $P,U$ 的乘积里。反向比较也一样。余项各有两条跨团腿，将两条都切出，余下矩用一作界。固定模板可在有限图操作后送极限。固定位置上的这些比值还有[有界移荷](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)给的一致常数上界。由降阶乘公式和重数矩，这同时给出固定模板改动后的第二份及固定两端流的局部极限。这里高温侧的原局部极限由 Ginibre 与无磁化端点的平移不变唯一性得到。

下面指出[混合单根识别](ray.md#允许混合的单根识别)中需要更换的输入。第一份流的权改为 $\nu_i$，换根到 $z$ 后正好是 $\nu_z$。用[背景单访与两访](../../../ising-to-o-n/work/switch/background.md#定理)及[保序两访](../../../ising-to-o-n/work/xy-threshold/separation.md#保留顺序的二访界)，从 $o$ 出发的开迹命中指示满足
$$
 \begin{aligned}
     \mathbb E I_z&=\mathbb E_{\nu_z} K^P_{oz}\longrightarrow G_*(o,z),\\
     \limsup\mathbb E I_z I_w
       &\le G_*(z,w)
                \big(\sqrt{G_*(o,z)}+\sqrt{G_*(o,w)}\big)^2 .
 \end{aligned}
$$
第二式的两种顺序分别在 $\nu_w,\nu_z$ 下对 $K^P_{oz}K^P_{zw}$ 及 $K^P_{ow}K^P_{wz}$ 积分，交叉项用 Cauchy。

迟到量也按同一证明。对固定点 $x$，[每次访问的前缀比较 (2)](../../../ising-to-o-n/work/embedding/association/difference-line.md#每次访问的前段比较)取背景 $P$，常数只用两枚背景腿。令 $V_x^{>m}$ 为第 $m$ 步以后访问 $x$ 的次数，以 $\mathbb E_{ox}^P$ 表示两份归一的 $P+o-x,P$ 流加差向配对。原实验的平均迟到次数至多为
$$
      C\sum_{v,b} \sqrt{\nu_o(v,b)\nu_x(v,b)}
                       \sqrt{K^P_{ox}\,\mathbb E_{ox}^P V_x^{>m}}.
$$
这是将原前缀比较的未归一式除以 $c(P+o-v)G(b,v)$，开方后用 $\nu_o$ 积分。对固定模板的两份流，局部极限的固定两端开迹有限步完成，$x$ 处度数又有一致二阶矩，故上式先送温度再放大 $m$ 趋零。固定温度时亦可先用有限盒和任意有限组 $v,b$ 做上述比较，再放开这些截断。

最后在开迹访问 $z$ 时，将 $z$ 的最后一次离开以后的尾段反向，第一份流的荷改为 $P+o-z$，第二份改为 $P+z-v$。对 $v,b$ 的权改为 $K^P_{oz}\nu_z$，第一份的局部律因上面的中性比较趋于普通固定端 $o-z$。尾段回到测试窗口的误差由迟到量及壳计数二阶矩控制。于是[多壳换源 (7)、(8)](ray.md#多个壳层上的换源)逐式成立，得到所称单源极限。特别地，对任意只在固定有限窗改动的 $0<r\le1$，
$$
        B^r=\tfrac12\sum_{v,b}
               r_o r_b r_v^2 c^r(2v-o-b),\qquad
        B^r/B\longrightarrow r_o\Lambda_o(r),                       \tag{3}
$$
其中 $c^r$ 取边强 $\beta r_i r_j$，不缩放外腿，$\Lambda$ 属于 $\beta_\chi$ 的零场普通一荷。确实改图的有向重数乘子在固定窗中有界，真空配分比有正下界，$v,b$ 都逃离该窗，故按[有限处削弱比](ward.md#有限处削弱与完整横向路径)取极限即可。该收敛对使用同一有限窗的半径一致。

## 在中间的时间标记处切开

在 $M_3$ 的积分中，将三个时间按先后排列，在中间时间处切开，切口位置记为 $x$。如[时间标记切开 (5)](segment.md#任意余图上的时间矩)，前段按 $W_{ox}$ 并带一个时间标记，记余半径为 $r$。后段从 $x$ 到 $b$ 的权为 $r_x r_b W_{xb}^r$，且在 $v$ 的一枚时间标记多付 $r_v^2$。由一阶矩公式，给定前段，后段带标记的和恰为以 $x$ 为根的 $B^r$。把 $x$ 平移到原点后反向前段，得到
$$
             \frac{M_3}{B^2}
               =\mathbb E_{B}\left[\frac{B^r}{B}\right].             \tag{4}
$$
右边按从 $o$ 出发的普通链对所有终点求和，权乘 $L$ 后以 $B$ 归一，再读其完整剩余半径。切开式可先用有限盒和指定标记位置，在全格按非负性求和。对固定前段及其时间，余图只有有限处削弱，固定端链在有限步完成，固定位置的插入积分因此可用总质量和前缀逼近。自由盒的体外尾也可用每次标记处切开的四个 $G$ 的乘积支配，固定 $\beta<\beta_\chi$ 时可和。

在带一枚时间标记的链中，标记位置为 $v$，终点为 $b$ 的概率正是 $\nu_o(v,b)$。在该标记处切开并将后半段反向，得到从 $o,b$ 至 $v$ 的两条链。条件分布恰是上节第一份 $o+b-2v$ 的有向流及均匀入出配对。确实，在 $v$ 把一段停留分成两份，Jacobian 为一。改向后两枚负外腿的接法有两种等权选择，合计的链质量为 $c(2v-o-b)$，未指定接法的时间标记质量为其一半。每条链的各次时间仍按本点统一的单纯形分配，可分别由两条开迹取出后的真空权核对。特别是标记以前的前缀与从 $o$ 腿读的第一段相同。标记位置逃离固定窗，故由上节的局部极限，任意固定步的带标记前缀趋于 $\beta_\chi$ 的普通单臂。

在 (4) 中将 $r$ 换成仅扣去头 $m$ 个配对时间的 $r^{(m)}$，Ginibre 给上界。由 (3)，(4) 的上极限不超过
$$
              \mathbb E_o[r_o^{(m)}\Lambda_o(r^{(m)})].
$$
送 $m\to\infty$ 后，[普通单臂的耗尽](../../../ising-to-o-n/work/embedding/association/last-exit.md#结论)使此项趋零。再用 $4M_2^2\le6 B M_3$ 即证 (1)。

## 在原图上保留完整的前段

在原图上先保留两枚或三枚标记，下一枚标记处切开，以后每隔一枚标记切开。由[分组时间矩 (5)、(6)](segment.md#任意余图上的时间矩)，对 $j\ge0$ 有
$$
             M_{2+2j}\le M_2 B^j,\qquad M_{3+2j}\le M_3 B^j .
$$
故 (1) 给 $u^2$ 及以上各项之和至多为 $(u^2 M_2+u^3 M_3)/(1-u^2B)=o(uB)$，得到 (2)。由[纵向路径公式 (3)](segment.md#纵向路径多出的指数)，在零场有限图上纵横二点之差不超过 $W_{ob}[(e^{u L}-1)]/2$，取本图的 $W$。高温侧在上述窗内可过自由极限，因为对每个固定阶的标记和有乘积支配，而几何尾由 (1) 之外的粗界 $M_{2j}\le\chi B^j,\ M_{2j+1}\le B^{j+1}$ 一致控制。原无扰动二点的一半介于两者之间，且由[零融合](../../../ising-to-o-n/work/xy-threshold/susceptibility.md#零融合系数时倒数导数消失)有 $u B\le c_0\sqrt B=o(\chi)$，故得到 $\ell^1$ 比较。


## 纵横两点的展开

把单点易轴系数记作 $a$，即加 $aX^2$；不另加增键。记零场自由二点为 $P_a(b)=\langle X_oX_b\rangle_a$，$T_a(b)=\langle Y_oY_b\rangle_a$，令 $H(b)=\sum_v c(2v-o-b)$。对任意固定 $0<c_0<1$，在 $0<a\le 2c_0/\sqrt B$ 上一致有
$$
 \boxed{\quad
  \left\|P_a-G/2-a H/8\right\|_1
       +\left\|T_a-G/2+a H/8\right\|_1=o(a B).
       \quad}                                                       \tag{5}
$$
特别地，纵横两行和分别为 $\chi/2\pm aB/4+o(aB)$。这里允许的窗比直接令 (2) 中 $u=a$ 得到的窗多一个因子二。事实上 $a_c(\beta,1)\ge2/\sqrt B$，对任意高温侧温度成立。

证明时在[纵向路径公式 (3)](segment.md#纵向路径多出的指数)的压强损失中，先取出常数项
$$
                    D_{a,h}(r)=aL/2+D',\qquad D'\ge0 .
$$
因为 $a X^2=a/2+(a/2)\cos2\theta$，常数项在余图乘 $r_v^2$，其余用 Ginibre。故正场时纵向磁化除以场至多为 $\tfrac12\sum_b W_{ob}(e^{aL/2})$，可先取有限盒用分组估计，得上述 $a_c$ 下界。

零场时令 $u=a/2$，在有限盒中有
$$
               P_a(b)+T_a(b)= W_{ob}(e^{-D'}\cosh(uL)),\qquad
               P_a(b)-T_a(b)= W_{ob}(e^{-D'}\sinh(uL)).
$$
这里先只在本段用相应有限盒读数。左边第一项由 Ginibre 至少为 $G(o,b)$，所以
$$
    0\le P_a(b)+T_a(b)-G(o,b)\le W_{ob}(\cosh(uL)-1),
    \qquad W_{ob}(1-e^{-D'})\le W_{ob}(\cosh(uL)-1).
$$
因此
$$
        |P_a(b)-T_a(b)-u W_{ob}(L)|
                   \le 2 W_{ob}(e^{uL}-1-uL).
$$
最后一步将 $e^{-D'}\sinh(uL)$ 写成 $\sinh(uL)-(1-e^{-D'})\sinh(uL)$，用 $\sinh s\le1+(\cosh s-1)$ 估损失。右边各时间矩及其几何尾可如上节送到全格。再对 $b$ 求和，(2) 与 $W_{ob}(L)=H(b)/2$ 就给 (5)。
