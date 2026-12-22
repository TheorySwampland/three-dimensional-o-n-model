# 指定配对的整条轨迹与给定旧路后的独立性

取[指定配对](pairing.md)的三维有序点和非负光滑紧支端窗，$2\le N<\infty$，$\alpha R^2 h_R\to a\in[0,\infty)$。$h_R=0$ 取沿 $X$ 的纯态。每格步时间为 $R^{-2}$，位置除以 $R$，按标签次序从第一端走到第二端，线性插值，保留总时长并在结束后保持不动。用时长的通常拓扑和路径在紧时段上的一致拓扑。以下为研究证明，待复核。

记 $\Gamma,\Lambda$ 为两张固定长度的端窗表。$d\Pi_\Gamma$ 计第一张表指定配对的完整微观路，$d\Pi_{\Lambda\mid\Gamma}$ 计在沿旧路升维后第二张表指定配对的路。两者都是只除以各自背景配分的有限测度。取[布朗参考桥](route.md)
$$
    \mathcal B^a_{g,l}(F)
       =\frac{m^2}{2d}\int dx\,g(x)\int_0^\infty e^{-at}
               \mathbb E_x[l(B_t)F(t,B_{\cdot\wedge t})]\,dt ,
           \qquad \operatorname{gen}(B)=D\Delta .
$$
仍记 $d=3\beta\nu(X_0X_{\mathbf e_1}-Y_0Y_{\mathbf e_1})$，$\alpha=m/(2d)$，$D=\rho/(2d)$。对任意新路整条轨迹的有界连续联合测试 $F$ 及 $1\le p<\infty$，
$$
 \boxed{\qquad
     \int\left|\int F\,d\Pi_{\Lambda\mid\Gamma}
                 -\left(\bigotimes_{(g,l)\in\Lambda}
                              \mathcal B^a_{g,l}\right)(F)\right|^p
                                   d\Pi_\Gamma\longrightarrow0 .
       \qquad}                                                       \tag{1}
$$
空旧表给全部指定桥的轨迹联合收敛。(1) 还允许对旧路按任意随尺度改变的有界事件筛选。它把[同尺寸有序矩阵检验](route.md)扩展到全部连续轨迹检验，免去从固定阶矩阵恒等式恢复行进次序的问题。

## 一　以整条场链取代新路

先取 $a>0$，恰用 $h=a/(\alpha R^2)$。在此正场体极限图，取每条场腿开链的两个方向，零步链也计两个方向。以 $x_P,y_P$ 表按该方向的首尾，$W_P$ 表完整定标记录。定义
$$
   \mathcal E_{g,l}
       =\frac{\alpha^2}{a^2 R}
               \sum_{P\ {\rm 有向}}g(x_P/R)l(y_P/R)\delta_{W_P}.
$$
对任意有界连续 $F$，
$$
      \mathcal E_{g,l}(F)\longrightarrow\mathcal B^a_{g,l}(F)
                      \quad\text{于每个固定阶范数}.                  \tag{2}
$$
这是[场腿平均 (3)](site.md#三弱场用真正的场腿)中不取矩阵、保留整条路的版本。具体地先限制时长在 $[\epsilon,M]$ 并限制在大物理盒内，作连续截断。将每条链的测试平分在全部访问上，$R^2/(|P|+1)$ 在截断下有界。由[两尾空间平均 (4)](../ordering/cloud.md#一从固定小盒到实际观察窗)拼回整条带时长的链，得确定极限。其均值也可直接从场腿根算，因每点场腿数的均值是 $h M(h)$，由[场腿出发的定理](../ordering/wiener.md#定理)得去截断后为
$$
      \frac{\alpha^2}{a^2}\frac{am}{\alpha}
           \int dx\,g(x)\,\mathbb E_x[l(B_T)F(T,B_{\cdot\wedge T})]
             =\mathcal B^a_{g,l}(F),
                  \qquad T\sim\operatorname{Exp}(a)
$$
且 $T$ 与 $B$ 独立。去截断的费用正由该根律的紧性控制。接触起点窗的场腿数除以 $R$ 有一致的任意固定阶指数矩，用[场腿计数的配分比](site.md#三弱场用真正的场腿)。故有全部固定阶范数收敛。

对 $\Lambda$ 中每对端窗选一条有向链，限制底下的无向链互不相同，记乘积后所得经验测度为 $\mathcal E_\Lambda^*$。对有界连续联合测试，(2) 给
$$
       \mathcal E_\Lambda^*(F)\longrightarrow
                 b_a(F):=\left(\bigotimes_\Lambda\mathcal B^a_{g,l}\right)(F)
                       \quad\text{于每个固定阶范数}.                  \tag{3}
$$
可先用有限乘积测试，再用期望测度的紧性及总量高矩在紧集上逼近。剔去重复链的代价在每个固定 $L^p$ 中是 $O(R^{-1})$，因为至少少一个自由选择，仍按同一个场腿数界估计。

给定旧路后，在升维的原场背景下记场链平均为 $\mathbb E_\Gamma$。有精确的
$$
              \int F\,d\Pi_{\Lambda\mid\Gamma}
                      =\mathbb E_\Gamma\mathcal E_\Lambda^*(F) .      \tag{4}
$$
这次沿[整链删除 (3)](leg.md#一精确的整链删除)只换标签。有限图上选出互异的场链，沿每条把两个场腿换成两个可辨标签，原链改用横色，两端乘回端窗。每条的权比为 $R^{-5}/h^2=\alpha^2/(a^2R)$，去掉场腿的阶乘由编号选择抵消。两端重合仍要分配到两个不同标签。沿途无额外点分母，先升维亦然。逆操作将所有新桥换回场链。固定 $R$ 的极限可先截断路长，旧路及新路用[指定配对的截断](pairing.md)，原场链用[有限链识别](../ordering/finite.md)和场腿数的矩界。以下支配也允许对旧路积分后传此式。

事实上 $d\Pi_\Gamma\,d\mathbb P_\Gamma$ 在仅保留场链时，相对未插入的场链律有密度，若旧表有 $k$ 条，则密度至多为
$$
                         Q_{\mathcal R}(Z_Y(w)^{2k}),
$$
其中 $w$ 盖住所有旧端窗，$Q_{\mathcal R}$ 为[删去红图后的自旋平均](leg.md)，$Z_Y(w)$ 为其横向 $R^{-5/2}$ 磁窗。确实先保留场链，旧路全部用横色并放开配对即可。该上界有任意固定阶矩，由条件 Jensen 及平均后恰为原图的横向磁矩。将 (3) 用此密度和 Hölder 转移，关于旧路用 Jensen，按 (4) 得 (1)。这也说明只须按旧路积分的版本，不必另作每条确定路下场链极限的选择。

## 二　撤场时保留微观筛选

现设 $\alpha R^2h_R\to0$。对任一固定表 $\Xi$，用 $D$ 表边长 $BR$ 的居中盒，记 $\Pi^D$ 为所有路都在盒中的部分。则
$$
    \lim_{B\to\infty}\limsup_{R\to\infty}
       \|\Pi_{\Xi,h_R}-\Pi^D_{\Xi,h_R}\|=0 .                         \tag{5}
$$
可直接用[占用证明的第二节](route.md#二时长和各阶矩)。也可仅用普通横向磁矩。指定一条出盒的桥，其余端放开配对后总质量由余图横向偶矩上控，该矩关于单桥测度的二次矩由条件 Jensen 和原图更高横向磁矩上控。单桥出盒质量由[半径界 (1)](../arm/visit.md#结论)至多为 $C/B$，故 Cauchy 后按有限条数相加得 (5)。此证对任意小场一致。

固定 $B$ 后取 $b>0$ 足够小，$h'=b/(\alpha R^2)$。用[盒内变差 (1)](local.md)于 $\Xi=\Gamma,\Gamma+\Lambda$，并按 (5) 放回盒外部分。则两张表各自满足
$$
     \limsup_R\|\Pi_{\Xi,h_R}-\Pi_{\Xi,h'}\|_{\rm TV}
                        \le C_\Xi B^{-1/2}+C_\Xi B^{1/2}(b/\alpha)^{1/4}.
                                                                    \tag{6}
$$
对 $p=1$，(1) 左侧正可写为对旧路任意 $|A|\le1$ 的
$$
        \left|\Pi_{\Gamma+\Lambda,h_R}(A F)
                         -b_0(F)\,\Pi_{\Gamma,h_R}(A)\right|
$$
取上确界。用 (6) 换场，第一节控制 $h'$ 下的式子，且 $b_b(F)\to b_0(F)$ 由三维牛顿核局部可积及端窗紧支。先送 $b\downarrow0$ 再送 $B\to\infty$ 即得。对更高阶，$\Pi_{\Lambda\mid\Gamma}$ 的总量仍由余图横向磁偶矩上控，关于 $\Pi_\Gamma$ 的任意整数次矩由条件 Jensen 和放开全部配对上控，插值即得 (1)。

最后若 $\alpha R^2 h_R\to a>0$ 却不恰等于 $a$，在第一节改用实尺度 $R'=\sqrt{a/(\alpha h_R)}$，$R'/R\to1$。只须同时作趋于恒等的空时伸缩并改动端窗。由第一节的紧性和共同大窗的总量界，一致连续逼近即给原尺度结论。
