# 质量形式的相对小量

三维零场自由 XY 于 $\beta_\chi$ 的研究推导，待复核。W 表示[非零全格距磁极限](../normalization.md)。$B,C$ 是[正半径二次形式](../modular/pencil.md)的一次项和常数项。这里不要求单盒恢复或格点压强界。

| 编号 | 结论 | 上游与范围 |
|---|---|---|
| Wf1 | [弱交换子](operator.md)在 $1+C$ 范数上的对角界使 $B/2$ 得到自伴实现，有公共算子核心。若相对 $C$ 的形式界为零，则每个固定流时刻的 $C$ 变化也有相对零界 | 一般闭二次形式。只需在 $C$ 的各有界谱带上检验，无需对算子笔参数一致 |
| Wf2 | [正半径的相对小量](mass.md)在 W 下给全局质量强交换。特别是 Wf1 的相对零界即给全阶磁共形 | Wf1、[局部相位](../modular/pencil.md)、[远置楔算子](../modulus/spectator.md)、[楔自同构和一次压缩](../modulus/criterion.md)。尚未从 W 推出所需的弱交换子估计 |
| Wf3 | [任意光面小盒的二阶差](curvature.md)。取 $H=P_u$、$Q=P_{y^2}$，平均 $H$ 能量高时 $Q[H\xi]-\Re\langle H^2\xi,Q\xi\rangle$ 与 $H[\xi]$ 之比的下确界趋于同一全局下确界。若其至少为一，便有全部磁矩共形 | W、[光向复制](../copy/pair.md)、[有限传播](../copy/window.md)、[截锥图差](../coboundary/mellin.md)。无需算子核心假设。仅需一侧高能界，尚未得到 |
| Wf4 | [物理能量的全局图界](energy.md)。只设弱交换子有限相对界，楔自同构在 $P_u$ 形式域上至多按群时间指数增长 | W、Wf1、[光面谱支撑传递](../copy/window.md)、[一份正半径输入](../copy/shape.md)，无需相对零界 |
| Wf5 | [楔自同构作用于原点](scalar.md)，再用物理平移延拓，仍给维数 $\Delta$ 的 Lorentz 标量。全部此类场相互强局域，保持每一楔代数 | W、Wf4、[点场平衡](../coboundary/boundary.md)、[模条带](../atlas/vector.md)、[联合整性](../modular/local.md)。也适用于该文一般的保楔群。未证明新点场在原磁点张成中 |
| Wf6 | [物理一次项的对数质量乘子](radial.md)由半径差的上下虚移给出。归一平移曲率的亏损为有界乘子 $\rho$，对应第二条解析带 | Wf1、Wf4、[质量谱序](../atlas/causal.md)。这里只作一次磁投影，未令它约化漂移 |
| Wf7 | [磁点响应](response.md)为 $-\rho/4$ 的严格正权积分。若磁点对自身的比例一阶导数非负且 $\rho\ge0$，得全阶磁共形 | Wf5–6，两个符号尚缺。无需正振子的谱假设 |
| Wf8 | [质量窗局域性](local.md)使质量导数亏损为常数，若外标准部分占满一次即得共形。[两份径向质量](product.md)在抽象算子层面给严格正常数及非平凡磁点倍数 | 局域性判据用 W 及[外整锥谱](../atlas/spectrum.md)，反向有限传播足以给所设局域性。例子没有构造磁局域网 |
| Wf9 | [开形状上的一次项域](block.md)。单侧局部 $F=i[b,C]\le K C+K_0 I$ 即有支撑不扩大的 $b:\mathcal D\to\mathcal V$ 局部算子表示，可按 $C$ 算子图延续不等式 | [形状速度](../modular/shape.md)，无需全局自伴性或反侧界。只测试支在该片中的 $C$ 光滑向量 |
| Wf10 | [一片开形状的单侧界](shape.md)给全域 $\mathcal R\ge(1-K/2)H$。亦可反向。若能在任意选的开片把 $K$ 取任意小，则全阶磁共形 | W、Wf3、Wf9、[光向复制](../copy/pair.md)。一次项、$C$ 均只在正半径内部使用，尚未给出 XY 的局部上界 |
| Wf11 | [单侧局部条件与全域精确界等价](return.md)。消掉 $K_0$，右端甚至可取 $K\inf_\tau A_\tau[w]$。正号 $K\le3-2\Delta$ 即得全阶磁共形 | Wf9–10、[径向预解式](../copy/harmonic.md)、[磁维数阈值](../copy/curvature.md)。不要求 $b$ 有自伴实现 |
| Wf12 | [正振子磁迹的复时间带](strip.md)。设 $d=\Delta-1/2$，$K=\mathsf M^2/4+R^2$，将磁点热迹乘 $(\sinh z)^d$ 后得到在 $|\Im z|<\pi$ 偶全纯的 $G$，$G''(0)$ 是外楔交半径差的严格正权积分 | W、[同阈值谱序](../atlas/causal.md)、[半径截断](../copy/harmonic.md)。不设曲率或角向界 |
| Wf13 | [磁点谱的正和式](lattice.md)。$d$ 以下的谱和 $d$ 以上偏离 $d+2\mathbb N$ 的谱有严格正权平衡，任一边消失即得精确格上权重及全阶共形 | Wf12。另证[磁点低谱检验](../copy/oscillator.md)，不经数值估计。尚未排除格外谱 |
| Wf14 | [半周期误差的高频下限](period.md)。若不共形，则每个充分大 $T$ 都有 $\|K(1+K/T)^{-m}(e^{i\pi(K-d)}-1)\gamma\|^2\gtrsim T^d$，$m>1+d/2$。高谱磁点支撑贴格距离为 $o(1/\lambda)$ 已足够给共形 | Wf12–13。只需沿一列判半周误差，无须给出低谱投影。回返估计未证 |
| Wf15 | [单侧等距半群](semigroup.md)。单侧有限界已给正时等距半群和右楔正规端同态。若 $h>0$，则 $\ker R\subset\ker\mathsf M$，一次没有零径漏失 | Wf11、[倒振子漂移](../modular/drift.md)、[零端极限](../modulus/dilation.md)、Wf4 的光向复制步骤。没有断言满射 |
| Wf16 | [相位优化与渐近速度](velocity.md)。$\mathcal R\ge hH$ 提升为 $\mathcal R\ge hH+(1-h)L^2/(4Q)$ 的二次型读数。任意 $h>0$ 均有 $Q[e^{itH}v]/t^2\to H[v]$ | Wf15、[半径一次项](../copy/harmonic.md)。这里 $H=\mathsf M^2/4,\ Q=R^2,\ L=i[Q,H]$ |
| Wf17 | [质量频率的幂极限](gaussian.md)。若 $0<h<1/4$，则 $|t|^{2h}b_o(t)$ 有有限非负极限，且 $((t^2+\nu^2)b_o(t))''\le 2(1-h)$ | Wf16、[外楔交半径的质量差](../atlas/causal.md)。只用曲率一侧。$h<d$ 时未消去整锥偏移 |
| Wf18 | [分裂平移的正振子](active.md)。$H=H_a+H_b$，余项 $H_b$ 与 $Q$ 交换，主动部分热群有精确高斯分解，$\ker H_a\subset\ker H$ | [两份正平移](../copy/remainder.md)、[排除正质量零半径](../modular/density.md)。需 W、压强前缀均值、角算子核心及反向曲率上界 $\mathcal R\le P_u$ |
| Wf19 | [余项质量的 Beta 律](beta.md)。在原点磁标签轨道的闭线性包，$Z_t$ 作用为正自伴 $e^{-tG}$，$0\le G\le d$，无 $d$ 本征值。$H_b/H$ 按 $\mathrm{Beta}(g,d-g)$ 混合，归一磁热迹按 $(\sinh s/s)^g$ 混合。若不共形，$g>0$ 必有正权重 | Wf18、Wf12。未设点场乘常数或给定重数。仍须排除余项 |
| Wf20 | [零向分母的动量极点](pole.md)。设与平移交换的 $0\le J\le E$ 给出局域 Lorentz 标量 $\chi=4[p,[J,\phi]]$，则首腿为 $\chi$ 的三阶及以上磁截断矩全零 | W。用空间旋转将 Ward 恒等式化为零向方向参数的一元多项式，再用方向角相位分离任意共线两腿 |
| Wf21 | [数值交换子](central.md)从 Wf20 使 $\chi$ 的全部磁交换子为数，继而 $\chi$ 高斯。面压强与高斯傅里叶上盖迫使 $\chi=0$ | Wf20、[面压强](../comparison/source.md)。取 $J=H_{\rm r}$ 可接 Wf19，所需标量性和零面接触的消失未证 |
| Wf22 | [等距半群恢复满射](onto.md)。W 与二进压强前缀均值有界时，$\mathcal R\le P_u$ 即有全阶磁共形。等价地，一片开形状中 $F[w]\ge-K_0\|w\|^2$ 即足够，已去自伴核心 | Wf11、Wf15 的反号、[整楔交织](../copy/implement.md)、[倒振子乘积](../modular/oscillator.md)、[横向逐窗比较](../copy/row.md)。尚未取得曲率的该侧符号及压强条件 |
