# 带指定磁腿的开迹分组

**条件引理，研究推导待复核。** 为实际升温 XY 的[有标记长波上界](../bound/marked.md)准备允许任意位置的版本。沿用该页的温度范围、标准柱假设、一荷单位 $v_R$ 及指数 $\sigma<3/4$，$R$ 为格距倒数。先在任意有限格点子图上工作，普通键强度 $0\le J_e\le b_R$，给一批非负纵场标签 $g$，同一点可按标签分开。每个场相当于与同一幽灵点的边，角零硬壁取极限或直接在内沿写入相应的纵场。

## 一次只看一批轨迹

指定 $m$ 枚磁腿，格点 $p_i$ 互异。令
$$
 \begin{aligned}
     r_i&=1\wedge\operatorname{dist}(p_i,\operatorname{supp}g)
                    \wedge\min_{j\ne i}|p_i-p_j|,\\
     D(S)&=\prod_{i\in S} r_i^{-\sigma}.
 \end{aligned}
$$
以内在物理单位读欧氏距离，假定各 $r_i>0$。定义正测度 $\mathfrak M_{P,g}$，在[幽灵开迹展开](../shell/wire.md#幽灵开迹的分组)中先给每枚磁腿加独立标签 $h_i\cos\theta_{p_i}$，取 $h_1\cdots h_m$ 的系数，再除以 $v_R^m$ 和原场 $g$ 的无偏置配分。每枚新标签恰有一次场端出现，称为指定端，其余称为普通场端。$P$ 是所有指定端的标号集。

给普通边实表 $A$。每个闭圈或开迹 $\gamma$ 的有向读数为 $w_\gamma(A)$。记 $\Xi_{P,g}(A)$ 为带给定符号磁腿及实偏置的读数，同样逐腿除以 $v_R$，分母用无指定端无偏置的 $g$ 配分。则
$$
    \Xi_{P,g}(A)\le
           2^m\, \mathfrak M_{P,g}
                    \bigg[\prod_\gamma\cosh w_\gamma(A)\bigg].     \tag{1}
$$
确实展开各余弦，所有符号的 Fourier 计数都非负。和遍全部符号后，轨迹的公平独立翻向仍成立，因为每枚指定端只要求计数为一，不再规定方向。

设给每条无向轨迹非负权 $\eta(\gamma)$，它只依赖该轨迹及其标签。$\eta\ne0$ 的轨迹所用普通场端仅来自一组 $g'\subseteq g$。则
$$
 \boxed{\quad
    \mathfrak M_{P,g}\!\left[\prod_\gamma(1+\eta(\gamma))\right]
       \le
       \sum_{S\subseteq P} C^{m-|S|} D(P\setminus S)\,
         \mathfrak M_{S,g'}\!\left[\prod_\gamma(1+\eta(\gamma))\right].
 \quad}                                                             \tag{2}
$$
$S$ 只取可能由若干非零权轨迹合起来用过的指定端集合。特别，若 $\eta$ 只支持两端都是普通场端的穿板轨迹，右边只取 $S=\varnothing$。

**推导。** 展开左边乘积，选定一批带 $\eta$ 的轨迹，设其用掉指定端 $S$，不能重复。按[抽迹后的配分比](../shell/wire.md#幽灵开迹的分组)使用 $0\le a_x\le1$ 的积分，余图非流项有因子
$$
       \frac{Z(J^a,ag)}{Z(J,g)},\qquad J^a_{xy}=a_x a_y J_{xy}.
$$
还要乘余图的 $\prod_{i\notin S}a_{p_i}\cos\theta_{p_i}/v_R$ 的期望。取各中心半径 $r_i/10$ 的互离盒，给定盒外角后，每个余下角点的预测模至多为该盒全正壁的中心磁化。补成临界整盒，按[一臂及磁单位比较](../thermal/warmwire.md#逐点联合读数与消端上界)除以 $v_R$ 后至多 $C r_i^{-\sigma}$。不足一个格步的盒直接用一，也被同式覆盖。有限子图有缺边时同一论证沿用，补强只用于取上界。因此余图的额外因子至多 $C^{m-|S|}D(P\setminus S)$。

现在删掉 $g\setminus g'$，由 Ginibre 余图之比只增，已选轨迹的显式权不变。将积分与已选轨迹求和，就是在 $\mathfrak M_{S,g'}$ 的同一乘积展开中限制所有指定端均由被选轨迹用掉。放松限制、求和即得 (2)。该步保留了余下普通场端，不要求各开迹之间独立。

## 留场和端点以外的余表

若 $\eta$ 只在一批轨迹上取 $\cosh w_\gamma(B)-1$，且实表 $B$ 到 $g'$ 的支撑及全部指定端物理距离至少 $cH$，$H$ 充分大，则 (2) 给
$$
    \mathfrak M_{P,g}\!\left[\prod_\gamma(1+\eta(\gamma))\right]
         \le C^m D(P)\exp\{\mathcal U(B)\}.                         \tag{3}
$$
其中 $\mathcal U(B)$ 可取任何在下列图中统一的无指定端对数矩上界。由原图再删点、断边、加钉正壁，普通边强度仍至多 $b_R$，全部纵场到表的距离至少 $cH/2$。

事实上，(2) 的每个 $S$ 项可在所有其它轨迹也补 $\cosh$ 因子。把所得量读成 $\prod_{i\in S}\cos\theta_{p_i}/v_R$ 与 $B$ 的未归一配对，按[带荷增边](../thermal/flow.md#带荷的非归一增边)把各 $r_i/10$ 盒壁钉正。加正场时在图上附一个公共幽灵点，以相反总荷补中性，普通边以外的实表为零，故该比较适用。钉壁后各内盒不遇 $B$，逐枚付 $C r_i^{-\sigma}$，外部无指定端，只读 $B$。若小盒半径不足固定格步数，可直接把中心钉正，仍有同一估计。将 $2^m$ 收入常数幂即得 (3)。

当 $B$ 是脉冲板的余表时，[小剂量界](../insertion/reach.md#小实剂量)在这类图中可一致使用。
