# 单列有轴值时的三次合图与单腿差商

**研究稿，待复核。** 三维最近邻临界自由 XY。沿一列 $R\to\infty$，设
$$
             g_R\ge c X_R/R^3,\qquad Y_R=R b(R)\le C                 \tag{1}
$$
以及在分离紧集上 $G_{\rm lat}/g_R\to G$。下文的解析应用还要用
$$
          G(y)=\int_{[0,M]} Y_m(y)\,d\mu(m),
                      \qquad 0<\mu([0,M])<\infty,                  \tag{2}
$$
即分离位置质量支撑有界，允许连续谱及方差归一的接触项。本页不对前后其它半径作尺度比较。以下隐常数允许依赖 (1)、(2)。

## 三次矩只用一个行和

用[分离合图](../angular/split.md)的记号 $p_{x-y}$。取两个格点窗 $A,B$，各自直径至多 $L R$，相互距离至少 $\delta R$，$0<\delta\le1\le L$。则
$$
   \boxed{\displaystyle
      \left\|\frac1{R^6 g_R^2}\sum_{x\in A,y\in B}p_{x-y}
        \right\|_3\le C (1+L+\delta^{-1})^C .}                     \tag{3}
$$
这里 $L$ 限制各自直径，不必限制两窗间距。由[三次合图的两个邻居](../angular/axis.md#三次合图矩只需严格小于三)，只须把其积分条件换成原格点的行和。具体在两个窗各三枚标记中，对任意固定六点构形，二分使每窗的一对互选最近邻分居两组，两个要求总能同时满足。若有平局，可在每窗只指定一对距离最小的标记。按[合图两次 Wick (4)](../angular/split.md#合并两组定向)，每一窗内最多两条边，各来自一份配对。若两条相同，则它们不是选出的最小对，可将一条换成该最小对而只放大上界。这里把所有同窗边的 $G_{\rm lat}$ 先按轴向的最大范数上界 $g(|x-x'|_\infty)$ 计算，故这一步可按距离比较。

由[位置比较](../../infrared/scale.md)及 (1)，跨窗边至多 $C\delta^{-3}g_R$，且
$$
      \sup_x R^{-3}\sum_{|x-x'|_\infty\le LR}
            g(|x-x'|_\infty)\le C L^3 g_R .
$$
后式在 $R$ 以内按轴点对应的固定倍小壳计入 $C X_R$，更远直接用 $g_R$。各窗剩下的是森林，逐叶求和即可，不要求严格小于三的向内幂。特别同点的大质量已由 $X_R$ 支付。

## 保留两个指数

取实相位 $u_e=R^{-1}a_i(w_e/R)$，$a$ 为支在单位盒的光滑实向量场，$\|a\|_{C^1}\le1$，$w_e$ 为正向键中点。令 $I=I(u)$，$U_s$ 为相位 $su$ 的自旋权比，取奇差商
$$
              Q_s=(U_{-s}-U_s)/(2s),\qquad s=2^{-j},\quad j\ge1 .
$$
其导数目标是 $\sum_e u_e j_e$。设
$$
                 X_R^i(f)=\frac{\sqrt2}{R^3\sqrt{g_R}}
                               \sum_x f(x/R)s^i_x .
$$
断言以下两项，首项在两支撑互距至少 $\delta$、直径与位置均在 $L$ 内使用。第二项取 $a,g$ 在坐标镜面同侧，$a$ 不触镜面，$g$ 的支撑到镜面距离至少 $\delta$，镜面到原点距离至多 $L$。对一般实平面使用最近的合法整格镜面。则有
$$
 \begin{aligned}
 \limsup_R \left|\left\langle
       X_R^1(f) X_R^2(g) \left(Q_s-\sum_e u_e j_e\right)
                                  \right\rangle\right|
        &\le C_{\delta,L}\|f\|_\infty\|g\|_\infty 2^{-j/3},\\
 \limsup_R \|Q_s X_R^2(g)\|_\vartheta
        &\le C_{\delta,L}\|g\|_\infty 2^{j/3},
            \qquad C_{\delta,L}\le C(1+\delta^{-1})^C e^{C L}.      \tag{4}
 \end{aligned}
$$
首项也可先对每一对磁点的误差取绝对值再积分。

事实上，[带磁源的相位差商](../angular/difference.md#带一根磁腿的相位差商只损失对数)在 (3) 下取 $k=3$，得到
$$
 \limsup_R\frac1{R^6g_R^2}\sum_{x\in A,y\in B}
                G_{\rm lat}(x-y)^2\,\mathbb E_{x-y}|I|^{4/3}
                                \le C(1+L+\delta^{-1})^C .
$$
这里 $A,B$ 分别取磁双窗或 $g$ 窗与镜像。确实独立两源流之差的绝对矩用 (3) 与 Hölder 指数 $3,3/2$，只用真空二阶矩 (1) 型界；均值按[逐面绝对和 (4)](../../ward/source.md#一阶响应的有限差商)有界。取 (2) 后在这些构形有 $G_{\rm lat}/g_R\gtrsim e^{-CL}$，故去掉一个该因子只损失 $e^{CL}$。再用
$|\sin r-r|\le C |r|^{4/3}$，以及两个不交相位差的乘积
$|\sin r\sin r'|\le C(|r|^{4/3}+|r'|^{4/3})$，按[非零相位的差商](../angular/difference.md#非零相位的差商)计算反射平方，即得 (4)。

这里未得到任意接近二次的矩指数。下面的[环域延拓](annulus.md)只使用 (4) 这对指数。
