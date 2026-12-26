# 有界正质量轮廓中的逐点磁荷系数

**研究推导，待复核。** 承接[大质量多单极](maximal.md#结论)。下面允许物理质量平方在每一个荷点附近按 $1/m$ 尺度分别改变，给出真实点插入下的热场局部律。这里用真实质量平方形变及原 GG 的共同加法中心。先取热力学，再去格距，最后令 $m\to\infty$。采用任一齐次可微点或单侧连续真空，再作紧支光滑实改权，完备定标及质量序见[同一原格的联合律 (2)、(5)](../current/unique.md#结论)。

## 设置和结论

给物理质量平方增量表
$$
                     \nu_m(x)=m^2 a_m(x),\qquad
                             0<\gamma\le a_m\le M<\infty .
$$
$a_m$ 在逐份有界的盒外是常量，盒径可随 $m$ 任意变化。记 $\mathcal M_{\boldsymbol d,\nu_m}(\boldsymbol y;0,h)$ 为采用此表，且以此表真空作分母的真实点核，读 $e^{iJ(h)}$。$q=\sum_j d_j\delta_{y_j}$ 中性，$1\le |d_j|\le8$，点在互离紧集内，可随 $m$ 变化。沿用[齐次定标](maximal.md#结论)的 $\sigma=\sum_j\Delta_{d_j}$、$D(q)$、$c_d$ 及 $u_q$。只要求各自的
$$
              a_m(y_j+x/m)\longrightarrow v_j(x)
                        \quad\text{在每个紧集上一致}.               \tag{1}
$$


用[布朗回路](massive.md#结论)的时长 $u$、占时 $O_v$ 及原点单荷相位 $\Phi_{d,0}$。定义
$$
     C_d[v]=c_d\exp\int
        \big(e^{-u/2}-e^{-O_v/2}\big)(1-\cos\Phi_{d,0})\,d\Lambda .
                                                                    \tag{2}
$$
则有
$$
 \boxed{\begin{aligned}
       m^{-\sigma}\mathcal M_{\boldsymbol d,\nu_m}(\boldsymbol y;0,h)
             &=
               D(q)\prod_j C_{d_j}[v_j]\\
             &\quad\cdot\exp\left[i(u_q,h)
                        -\frac{c_e^2}2(h,P_T h)\right]+o(1).
 \end{aligned}}                                                     \tag{3}
$$
任意固定组物理尺度光滑紧支磁通测试，复系数紧集一致，含各阶源导数。热场的微观读数见[下页](cloud.md)。若只关心按该点表自身归一的真实磁通概率，则不用 (1)，只需共同的正上下界。此时[密度及相对熵](densityflux.md#结论)也照旧。

式 (2) 绝对可积，因为固定 $u$ 的单荷损失积分是 $p_d\,du/(2u)$，括号因子在短端 $O(u)$，长端指数下降。对常量 $\lambda>0$，
$$
       C_d[\lambda]=c_d\lambda^{p_d/2}.
$$
特别，若 $a_m(x)=a(x)$ 固定，按实际点 $y_j$ 读取各自的 $a(y_j)^{p_{d_j}/2}$ 即可。常量背景和局部改动用同一公式。


## 真实磁通先除以点表配分

写 $M_m(s)=E_{\nu_m,q}e^{sJ(h)}$，$h$ 固定实。由[实倾斜的质量序](../current/unique.md#真实磁通倾斜的质量序)和[齐次极限 (1)](maximal.md#结论)，
$$
       \limsup_m\left[\log M_m(s)-s(u_q,h)
                          -\tfrac12s^2 c_e^2(h,P_T h)\right]
                              \le \tfrac{\sigma}2\log(4M/\gamma).
                                                                    \tag{4}
$$
分子比较 $2Mm^2$，分母比较 $\gamma m^2/2$，在各侧可微点任意逼近。只用两端真空下的各自点核。右端对所有实 $s$ 相同。

反向用[任意倾斜的 Gram 下界 (3)](../current/gram.md#同一正型的三个读法)，对每个实 $s$，
$$
       (\log M_m)''(s)\ge
                          \operatorname{Var}_{\nu_m,0} J(h)
                              =c_e^2(h,P_T h)+o(1).
$$
方差用[真空质量序](../gauge/order.md#有限环面)夹在同样两个齐次质量间。按实指数上界，沿任意收敛点表可再取整个生成函数的复紧集极限，实轴严格正由正负实幅度的 Cauchy 得到。故 (4) 左边差的极限在全实线上凸且上有界，必恒等于在零点的值零。逐变量解析及 Cauchy 求导即得归一磁通的结论。真空特征函数的高频支配仍由零增量真空给出，故[密度证明](densityflux.md#真空给统一上界)完全适用。


## 先把质量改变限在各点附近

暂取
$$
          a_m(x)=\lambda+\sum_j p_j(m(x-y_j)),\qquad \lambda>0 ,
                                                                    \tag{5}
$$
各 $p_j$ 为固定实光滑紧支，$\lambda+p_j\ge\gamma>0$，$\lambda\ge\gamma$。用齐次 $\lambda m^2$ 为基线，写
$$
        U_j(f)=\tfrac{m^2}e T(f(m(\cdot-y_j))),\qquad
        Z_m=E_{\lambda m^2,0}\exp[-\tfrac12\textstyle\sum_j U_j(p_j)].
$$
由[相隔窗口极限 (1)](separated.md#结论)，分母 $Z_m$ 趋于各自单窗分母之积，有限且严格正。具体地，用 $\sqrt\lambda\,m$ 代该页 $m$，再按固定比例换回 $1/m$ 的坐标，回路强度为 $e^{-\lambda u/2}d\Lambda$。均值按[有质量占时公式 (6)](../gauge/crossover.md#从局部质量到全空间)为 $-\sqrt\lambda/(2\pi)$，单荷均值为 $c_d\lambda^{p_d/2}$。所需指数权有共同 $1+\delta$ 次矩，因 $\delta>0$ 取得充分小后各表 $\lambda+(1+\delta)p_j$ 仍为正，由[热压强界](../gauge/thermal.md#结论)每片用 $O(m^{-3})$ 的体积乘 $O(m^3)$ 的压强差，片间在足够大 $m$ 时互离。


先固定这些质量窗，移动每个荷点到 $y_j+z_j/m$，$z_j$ 在固定紧盒。把所得 $m^{-\sigma}$ 倍的点核记作 $L_m(\boldsymbol z;\boldsymbol p)$。按[角概率变换 (3)](maximal.md#先对位置积分)，在各 $z_j$ 的积测试上有
$$
  L_m(\boldsymbol z;\boldsymbol p)
       =\frac{D(q_{\boldsymbol z})}{Z_m}
         E_{\lambda m^2,0}\left[
             e^{-\sum_j U_j(p_j)/2}
             \prod_j m^{-p_{d_j}} V_{d_j,\lambda m^2}(y_j+z_j/m)
                                      \right] .
$$
右边在 $z_j$ 坐标中按分布拉回。$p_{d_j}=\Delta_{d_j}$ 是指数，区别于质量窗 $p_j$。$D(q_{\boldsymbol z})=D(q)+o(1)$ 在这些盒上含所有固定阶 $z$ 导数。用刚才的指数矩、角测试的任意固定阶矩，乘这份确定系数可以直接用 Fourier 级数。因此同一多窗极限给出分布收敛
$$
   L_m(\boldsymbol z;\boldsymbol p)
       = D(q)\prod_j C_{d_j}\big[\lambda+p_j(z_j+\cdot)\big]+o(1).
                                                                    \tag{6}
$$
确实各中心按测试积分后共享一枚共同角，总荷零恰将其消去。于是只读每份独立回路上的单荷平均，热改权换掉时长强度 $e^{-\lambda u/2}$，单荷损失的变化就是 (2)。可先作短时截断后用 Poisson 公式，撤回时用同一 $1+\delta$ 界及角矩。这里未从角场的分布极限直接取点。


## 点和质量窗一起移动

在 (5) 中允许中心 $\boldsymbol y$ 变化，始终把每个点和自己的质量窗一起移动。记
$$
         A_m(\boldsymbol y;\boldsymbol p)
                   = Z_m L_m(\boldsymbol 0;\boldsymbol p).
$$
当 $\boldsymbol y$ 处于互离紧集、$\boldsymbol z$ 固定有界时，
$$
          A_m(\boldsymbol y+\boldsymbol z/m;\boldsymbol p)
                   - A_m(\boldsymbol y;\boldsymbol p)\ \to 0.        \tag{7}
$$
证明中保留 $Z_m$，这样 $A_m$ 是齐次真实反射空间内带热指数读数的配对。若某一坐标的切面将中心分成两部，留有固定物理间距，则一部的整体位移沿任意一个坐标有固定复盘内的一致全纯界。由[谱锥](light.md#结论)和空带半群，这只需两端镜射范数有界，见[整组平移](atlas.md#只考察积测试的频率)。每个镜射平方是另一张配平表，镜像点及原点仍互离，质量表有同一上下界。其新分母仍由上述压强给一致上界，已归一点核上界只须按质量序用常量上端的[齐次点值](maximal.md#结论)。

现取任何收敛中心列。若极限的第一坐标互异，用所有后缀的整体平移及全体平移拼出所需位移，Cauchy 给 $O(1/m)$。若有相同第一坐标，按重合对数归纳。沿另一坐标切开两个第一坐标相同的中心，将切面一侧朝第一轴平移实距离 $s$，在 (7) 两项上做相同操作。两项之差有共同的复盘界。小正实区间上可令极限的重合对数严格减少，故在那里点态趋零。由正常族与唯一性得原点差也趋零。这证明 (7)。


$Z_m$ 在两项上均趋于同一正数，所以 (7) 对去掉 $Z_m$ 的量也成立。取每个 $\eta>0$ 充分小，选紧支光滑上下窗
$$
               p_j^\pm=p_j\pm C_j\eta\psi_j ,
$$
其中 $\psi_j$ 在 $p_j$ 支撑及其单位邻域上一，$\psi_j\ge0$。使 $|z_j|\le\eta$ 时
$$
                     p_j^-(x)\le p_j(x-z_j)\le p_j^+(x).
$$
保持共同的严格正下界。由质量序，对移动到 $y_j+z_j/m$ 的点表有
$$
      L_m(\boldsymbol z;\boldsymbol p^-)
         \le L_m(\boldsymbol 0;\boldsymbol p)+o(1)
         \le L_m(\boldsymbol z;\boldsymbol p^+),
$$
中项取 (7) 中与各点一起移动的归一核。每个 $z_j$ 用半径 $\eta$ 的光滑概率密度积分，应用 (6)，再令 $\eta\downarrow0$，由 (2) 的可积界得 (3) 在 (5) 的结论。

## 窗外全放开

一般 (1) 下，先取固定大 $R$ 和小 $\eta>0$。在每个半径 $2R$ 的重标球上用光滑 $v_j'$ 一致逼近 $v_j$，误差至多 $\eta$。取在半径 $R$ 上为一、半径 $2R$ 外为零的光滑切口 $0\le\chi\le1$。用下、上两张 (5) 的表，分别以 $\lambda=\gamma/2$ 和 $\lambda=2M$ 为基线，在各重标球内换成
$$
                     (1-\chi)\lambda+\chi(v_j'\mp 2\eta).
$$

由 (1)，充分大 $m$ 时两表逐点夹住所给表，保持共同正下界。比较时在同一有限格先取严格有序的外部齐次参数并送周期，再送格距，因而允许中间给定单侧真空。应比较的是各自真空归一后的乘法定标点核。两端已由 (5) 的证明识别。先取这些极限，令 $\eta\downarrow0$ 再令 $R\to\infty$，每条有限桥最终在切口之内，(2) 的可积界使两端同极限。结合 (4) 后的归一磁通结论即证 (3)。

本页没有要求离开荷点的质量轮廓有连续极限。若允许背景退到零，(2) 的大时长控制及对归一磁通使用的 (4) 都不能照搬。
