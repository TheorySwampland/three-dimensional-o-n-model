# 从全轴报告得到真空圈的软命中上界

**研究推导，待复核。** 固定有限 $N\ge3$，在 [W、可积二荷纪录和共同子列](../continuation/weight/README.md#临界设定与量词)上工作。临界态是三维最近邻铁磁单位球面模型在偶周期磁化率端点 $\beta_*$ 的平移不变态，先取固定温度下的偶周期热力学极限。这里不比较自发磁化的起点。用[磁场与余张量](../frequency/residual.md#等式)的单位，
$$
     X_i=\sqrt2\,s_i,\quad n=R^3,\quad
     g_R=\mathbb E[X_0^1 X_{Re_1}^1],\quad
     b_R^2=\mathbb E[(s_0^1+\mathrm i s_0^2)^2(s_{Re_1}^1-\mathrm i s_{Re_1}^2)^2] .
$$
记 $X$ 为极限高斯磁场，单色协方差为正 Yukawa 混合 $G$。张量窗的极限为 $\alpha{:X^{\mathsf T}T X:}/2+E_T$，$T$ 无迹对称，余张量 $E$ 中心且和 $X$ 独立。再取子列令
$$
                         b_R/g_R\longrightarrow c\ge0 .
$$
由二荷上界比值有界。若 $c>0$，以下给出[分层小盒](screen.md)所需的上界。磁核不必为牛顿核。

## 结论

取[连续无色真空圈](../coloring/limit.md)的空间占用 $L_\gamma$，每枚圈在格点上把实际时间除以 $n b_R$。取非负非零连续紧支窗 $w$、非负有界紧支分片常值窗 $v$，支撑有固定坐标分面间隙。令
$$
 \begin{gathered}
     d\nu(x)=v(x)\,dx,\quad g_y(x)=G(y-x),\qquad
     (H_\nu u)(x)=\int G(x-z)u(z)\,d\nu(z),\\
     h_{t,\nu}(y)=t\,(g_y,(I+tH_\nu)^{-1}g_y)_{L^2(\nu)},
              \qquad \theta=N/2 .
 \end{gathered}
$$
窗 $v$ 的分片可取有限个长方体。任意固定 $t>0$ 有
$$
 \boxed{\qquad
    \mathbb E\sum_\gamma L_\gamma(w)
                     \big(1-e^{-tc L_\gamma(v)}\big)
                  \le\theta\alpha\int w(y) h_{t,\nu}(y)\,dy .
       \qquad}                                                      \tag{1}
$$
这一步先固定 $t,v$ 送格距极限。右侧是高斯场在 $\nu$ 上按精度 $t$ 给出线性报告后，单色点 $y$ 的预测方差。没有用给出整块真实自旋后的预测等于连续场最优线性预测。

## 报告和根处的方向

在有限偶周期图上给出
$$
        O_i=\sqrt{\frac{t\,v(i/R)}{n g_R}}\,X_i+\xi_i ,
$$
各 $\xi_i$ 为独立标准 $N$ 维高斯。在 $y_R/R\to y\in\operatorname{supp}w$ 处写
$$
   m_R=\frac{\mathbb E[X_{y_R}\mid O]}{\sqrt{g_R}},\qquad
   D_R^\circ=\frac{\mathbb E[s_{y_R}s_{y_R}^{\mathsf T}-I/N\mid O]}{b_R} .
$$
取 $e_R=m_R/|m_R|$，在零处任取单位向量。给定 $O$ 只添实外场。按[根闭迹的方向估计 (3)](../plateau/hit.md#预测的方向)，对 $e_R^\perp$ 中逐个方向用[实向量场的协方差](../../continuity/real-wick.md#被标记的一条路)。再用[全轴噪声的实际时间公式](../replica/loopinfo.md#有限图恒等式)，得到
$$
 \frac1{b_R}\mathbb E\sum_\gamma T^\gamma_{y_R}
    \left(1-\exp\left\{-\frac{t}{n g_R}
                    \sum_i v(i/R)T_i^\gamma\right\}\right)
            \le \frac N{N-1}\mathbb E[e_R^{\mathsf T}D_R^\circ e_R].  \tag{2}
$$
这里 $T_i^\gamma$ 是未定标的实际时间。具体地，若每个方向的未接场根路径权为 $K^\circ$，则后验的横向二阶矩至多 $K^\circ$，相加给出
$1-N K^\circ\le Nb_R e_R^{\mathsf T}D_R^\circ e_R/(N-1)$。
开放一枚真空圈的根时间，$N\mathbb E K^\circ$ 是带指数因子的根总重，去掉指数总重为一。指数里用 $X_i=\sqrt2\,s_i$，因此没有额外的 $1/2$。

## 只用磁预测的方向取限

假设 $v$ 有正积分，否则 (1) 平凡。在一张固定坐标镜面上把根的小邻域和 $v$ 分开。条件期望是收缩，给出 $O$ 不如给出镜面上全部自旋再给噪声和报告侧内部的随机性。因此[二荷在反射后平滑](../plateau/hit.md#二荷只在反射后平滑)和相同的单色计算都可用。具体地，对光滑概率近似单位 $\varphi_{\delta,y}$，令
$$
    M_R(u)=\frac1{n\sqrt{g_R}}\sum_i u(i/R)X_i,\qquad
    D_R(u)=\frac1{n b_R}\sum_i u(i/R)(s_i s_i^{\mathsf T}-I/N).
$$
则 $\sup_R\|D_R^\circ\|_2<\infty$，并有
$$
   \lim_{\delta\downarrow0}\limsup_R
   \left(
     \|m_R-\mathbb E[M_R(\varphi_{\delta,y})\mid O]\|_2
       +\|D_R^\circ-\mathbb E[D_R(\varphi_{\delta,y})\mid O]\|_2
   \right)=0.                                                       \tag{3}
$$
这里和下文的上极限均含先取热力学极限。确实给定镜面和对面，两个开侧独立。先在镜面求预测，预测平方由镜像二点表示，再投到报告即可。跨正距的磁核和二荷核连续，反射平方中四项相消，核可为一般的 $G,K$。

给定 $O$ 的磁预测可由[全轴报告的高斯回归 (2)](../replica/noise.md#结论)替换。该文 $k=1$ 的结论用于覆盖根邻域和报告区的一个固定大盒，$\varphi_{\delta,y}$ 对应的测试向量在该文的单位下二范数有界，报告精度至多 $t\|v\|_\infty$。在连续极限中，写
$$
      O(u)=\sqrt t\, X(\sqrt v\,u)+\xi(u),
$$
$\xi$ 为独立标准向量白噪声。高斯预测的点极限为
$$
       m= O\left(\sqrt{t v}\,(I+tH_\nu)^{-1}g_y\right),
           \qquad \mathbb E[m m^{\mathsf T}]=h_{t,\nu}(y) I .
$$
乘 $\sqrt v$ 指将 $L^2(\nu)$ 等距嵌入通常的 $L^2$。这里的回归可和格点磁窗、张量窗同时取限。事实上单色协方差核在大盒上以 Hilbert–Schmidt 范数收敛，见[平方尾](../continuation/space/read.md)首段，该处证明只用可积纪录和[普通增长](../twoplane/regular.md#结论)。乘 $\sqrt v$ 的分片常值化一致有界、几乎处处收敛，故相应预解式按算子范数收敛。点端的协方差列在报告支撑上以二次范数收敛，可先用平滑端再用 (3)。回归中格点白噪声部分与自旋独立，磁线性窗部分由算子范数作二次逼近。所以对每个固定 $\delta$，$m_R$ 和 $D_R(\varphi_{\delta,y})$ 联合收敛到 $m$ 和对应的极限张量窗。

因 $h_{t,\nu}(y)>0$，方向极限为 $e=m/|m|$。回到 (2)，先用 (3) 替换张量，再在期望内去掉张量的条件期望。对固定平滑张量使用联合极限，余项 $E$ 的贡献因独立性为零。高斯磁场给定 $O$ 的均值在 $y$ 附近二阶连续，误差协方差在颜色上是标量。去掉平滑后，右边趋于
$$
            \frac N{N-1}\frac\alpha2
               \mathbb E\big[|m|^2(1-1/N)\big]
                              =\theta\alpha h_{t,\nu}(y).
$$
该计算允许根随格距在所用紧集内移动。

最后将 (2) 乘 $w(y_R/R)/n$ 再求和。固定窗 $v$ 的不连续面几乎处处不被任何极限圈赋质量，由[同圈二点的绝对连续性](../coloring/limit.md#无色表与独立染色)即可。因此左边先只保留有限编号的圈，取极限再增加编号，得到 (1)。右边的收敛由根处一致界和连续极限给出。

若 $c=0$，固定强度的同一报告在 (1) 左侧没有给出有效削弱。把报告强度随格距增大到 $g_R/b_R$ 的量级需要新的磁预测估计。
