# 用末图的一条续臂交换弱桥的后段

**研究推导，待复核。** 沿用[报告处的一访](../frame/column.md#尚未消去的量)的三维最近邻零场三四分量、偶周期磁化率端点的同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外条件和有效尺度。旧路后选定合格表 $q$，取任意非负弱端 $W$ 及非负非零光滑终窗 $f$，$V_q(W,f)=1$。以下 $f_i=f(i/s)/(s^3\sqrt{g_s})$，$m=s^3 b_s$，$e=b_s/\sqrt{g_s}$，时间除以 $m$，位置不放缩。$K$ 是 $f$ 正集内的紧盒。没有假定 $b_s/g_s$ 有正底。

按 $\nu=\mu^q_{W,f}$ 读主桥 $\Gamma$，用 $p$ 表末图。真实停法 $\sigma$ 选出 $D\subset sK$，未停或已结束时取空。假设
$$
       \mathbb E_\nu \frac1m\sum_{j\in D} B_j^p(f,f)\to0,\qquad
       B_j^p(u,f)=\int T_j\,d\mu^p_{u,f}
             =\tfrac12\langle z_j^2\bar z_u\bar z_f\rangle_p ,
$$
其中 $T_j$ 是原始时间。

## 一处真正的三臂接点

取 $t$ 在 $\sigma$ 以后，$x=I_t\in sK$。给出完整主桥，再在 $p$ 中另读一条 $x\to f$ 的普通桥 $A$，保留全部步列和实际时间，不加权的联合测度为
$$
       d\mathcal F=
       \mathbf1_{\{\sigma<t,\ I_t\in sK\}}
         \,d\nu(\Gamma)\,dt\,\frac{d\mu_{x,f}^p(A)}{e}.
$$
因此主桥和 $t$ 的边缘相对原积分只多一份 $V_p(x,f)/e$。把 $t$ 以前的主桥接上 $A$，记新主桥为 $\widetilde\Gamma$、末图为 $\widetilde p$，被卸下的原后段记作 $\widetilde A$。两条主桥从 $t$ 开始可以完全不同，仍共用此前的报告。

这个交换保持 $\mathcal F$。确实在 $x$ 切开一次停留，按[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)，前段的末停留与 $t$ 的积分给出一份 $m^{-1}$，其余两支只要共用同一份余量即可。两支在接点各有自己的首停留，终窗一样，总配分比只看三支合计的时间。报告在切口以前触发，未预读余时或终点。允许两支各有零步，仍各含首停留。真实停法的随机种子保持不变。

记 $L_{\widetilde A}(D)$ 为卸下的原后段在 $D$ 的定标时间。在测度
$$
                       d\mathcal G=L_{\widetilde A}(D)d\mathcal F
$$
上，每个固定 $\delta>0$ 都有
$$
 \boxed{\qquad
    \mathcal N_\delta(\widetilde\Gamma,t)
       :=\frac1{e^2}\int_{\substack{u>\sigma,\ \widetilde I_u\in sK\\
                   |(\widetilde I_u-x)_1|<\delta s}}
                     V_{\widetilde p}(x,\widetilde I_u)\,du
                       \longrightarrow+\infty
                     \quad\text{依测度} .\qquad}                    \tag{1}
$$
这里的发散指任何有界下档的质量都趋零，不对 $\mathcal G$ 的总质量作归一。新主桥的核在它**整条走完**后读，不把两刀间的原时间加回。与[仅恢复中段的二点](../rise/common.md#仅加回中段)读的图不同。

### 在新主桥上作一次对偶

令
$$
       S_D(p)=\sup_{a\ge0,\ V_p(a,a)\le1}
                        \frac1m\sum_{j\in D}B_j^p(a,f),\qquad
       \epsilon_s=\mathbb E_\nu S_D(p)^2=o(1).
$$
最后一步由[末图的方差探针 (1)](../axispair/dual.md#末图任意有界方差窗)。对新主桥及其上每个时刻另给任意 $0\le J_t\le1$，允许看完整新主桥。把交换后的变量改记为 $\Gamma,p$，定义
$$
        a_J=\frac1e\int_{\sigma<t,\ I_t\in sK} J_t\delta_{I_t}\,dt .
$$
按交换恒等式把卸下的一支积掉，有
$$
 \begin{aligned}
   \int J_t(\widetilde\Gamma)\,d\mathcal G
      &=\mathbb E_\nu \frac1m\sum_{j\in D} B_j^p(a_J,f)\\
      &\le\epsilon_s^{1/2}
             \big(\mathbb E_\nu V_p(a_J,a_J)\big)^{1/2}.             \tag{2}
 \end{aligned}
$$
取 $J_t=\mathbf1_{\{\mathcal N_\delta(\Gamma,t)\le M\}}$。能量展开中第一坐标相隔小于 $\delta s$ 的项至多 $M$ 乘整桥在紧盒的时间。其余项去掉两个指示，用[末图的弦 (3)](../axispair/chord.md#旧路后的一根弱桥)，时间对积分除以 $e^2$ 后的一次均值至多 $C_\delta$。于是
$$
          \mathcal G\{\mathcal N_\delta\le M\}
            \le \sqrt{\epsilon_s(CM+C_\delta)} .                    \tag{3}
$$
这也允许 $M\to\infty$、$\delta\downarrow0$ 足够慢。式 (2) 还允许在每份样本和时刻另选折扣，不必在给定 $\Gamma$ 以前固定一套上界。

## 回到没有新增臂的桥

对原桥和 $t$ 记
$$
    z_{\delta,M}(\Gamma,t)
      =\frac1e\int \mathbf1_{\{\mathcal N_\delta(\Gamma_{<t}A,t)\le M\}}
                                                      \,d\mu_{x,f}^p(A).
$$
此量不使用新桥卸下部分的 $D$ 时间。若要完全去掉停法依赖，可把定义 $\mathcal N_\delta$ 中的 $u>\sigma$ 放宽为新主桥全部时间，所得 $z$ 只会更小。由 (3)，在
$$
      \mathbf1_{\{\sigma<t<v,\ I_t\in sK,\ I_v\in D\}}d\nu\,dt\,dv
$$
上 $z_{\delta,M}\to0$ 依测度。因而在任何 $V_p(x,f)\ge c e$ 的部分，按 $p$ 中 $x\to f$ 的**概率**读另一条臂，(1) 同样成立。这里不要求 $V_p(x,f)/e$ 有上界。只需在任意假定有正量的上述两刀测度上找到一个有正量的部分，同时满足此下界及重接后以正概率有界的局部能量，即能推出[一访绝对连续性 (6)](../frame/column.md#尚未消去的量)。

最后这个用法仍有两个问题。真实主桥末图上的 $V_p(x,f)$ 可以因接点已有两条臂而小于一腿响应单位。在另一端，即使单点 $V_{\widetilde p}(x,x)$ 有界，定标能量里同次原始停留也要除以 $m e^2$，在宽纪录上不能把 (3) 的近档直接并到分离档。
