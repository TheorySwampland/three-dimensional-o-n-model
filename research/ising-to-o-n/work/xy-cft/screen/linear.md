# 薄壳上只检验一阶磁化的方差

**研究推导，待复核。** 沿用[匹配单层的熵估计](entropy.md)，仍取同一有限自由环及同一报告。下面以一类指定向量函数的方差和梯度平方代替正预测密度的熵。所用随机内端附加资料是同一个真实样本上标准的高斯增精度。以此为条件后，检验的函数只由内端每个格点的第一谐波组成。未证明相应的方差不等式。

## 附加记录

给定实际报告 $Y=y$。写 $X=(s_i)_{i\in A_-}$ 为内端各圆周自旋的二维坐标。取独立标准 Brownian 运动，读
$$
                   Z_u=u X+W_u,\qquad 0<u<\infty .
$$
记 $\mu_u=P(\sigma\mid y,Z_u)$，$E_u$ 表给定 $y,Z_u$ 的期望，也允许加入[卷积辅助记录和高斯边记录](entropy.md#对数导数有界的辅助记录)。因为 $|s_i|=1$，给定 $Z_u$ 只在内端加场 $Z_u$。不向外端加场，也不指定自旋取值。

用前文的 $U_t,D_{t,\alpha}$，注意 $u$ 为新增精度，$t$ 为原格切口。定义
$$
 \begin{aligned}
       h_{t,\alpha,u}&=E_u[X\mid D_{t,\alpha}],\qquad
       g_{t,\alpha,u}=E_u[h_{t,\alpha,u}\mid\sigma],\\
       v_t(u)&=E_u|E_u[X\mid U_t]-E_u X|^2 .
 \end{aligned}
$$
$t>m$ 时 $U_t$ 改为 $A_+$。$g$ 只读切口 $I_t$ 内的原角。能量 $\mathcal E_t^u$ 用[薄壳二次型 (1)](entropy.md#薄壳上的量)把 $\mu$ 换成 $\mu_u$，向量各分量相加。令
$$
  \begin{aligned}
   V_t(y)&=\int_0^\infty\int_1^2 E\big[
                  \operatorname{Var}_{\mu_u}g_{t,\alpha,u}\mid y\big]
                                                   \,d\alpha\,du,\\
   H_t(y)&=\int_0^\infty\int_1^2 E\big[
                  \mathcal E_t^u(g_{t,\alpha,u})\mid y\big]
                                                   \,d\alpha\,du .
  \end{aligned}
$$
$V_t$ 中取各实分量方差之和。置 $C_t^*=V_t/H_t$，$0/0=0$。足够的条件是
$$
       \frac1{\log R}\sum_{t=1}^m \frac1{K+C_t^*}
                         \longrightarrow\infty\quad\text{于概率}.     \tag{1}
$$
例如对一张均匀随机切口有 $C_t^*=o_{\Pr}(L/\log R)$。只要对一套指定的条件磁化族取积分后的比。这里无需在单个 $u$ 的全部函数上估计 Poincaré 常数，亦不要求在任一边界输入上取最坏值。

## 由向量方差恢复熵

令 $Q_t=I(A_-;U_t\mid Y=y)$。给定 $y$ 后，$U_t$ 的生成无需 $W$，所以
$$
             2Q_t=\int_0^\infty E[v_t(u)\mid y] \,du .               \tag{2}
$$
事实上，$Z_u$ 的整个过去在给定末值后只是布朗桥。给定或不给定 $U_t$ 时，轨道的两种条件漂移分别为 $E_u[X\mid U_t]$、$E_u X$。两路径相对熵等于半个漂移差平方积分，见[条件漂移的比值过程](../pressure/response.md#比值过程)，亦可直接对两份有限维高斯混合的对数似然用 Itô 公式。先取有限精度再令精度增加，由 $Z_u/u\to X$ 几乎处处和信息单调收敛得到 (2)。在固定 $y$ 和格图下，内端与切口相离，$(X,U_t)$ 的互信息有限。

固定 $u,Z_u$，给定 $D_{t,\alpha}$ 后 $X$ 与右侧独立。给定原角后 $U_{t+K}$ 和 $D_{t,\alpha}$ 使用互不交的辅助随机数。因此
$$
     v_{t+K}(u)\le\operatorname{Var}_{\mu_u}g_{t,\alpha,u}
              \le E_u|h_{t,\alpha,u}-E_u X|^2\le v_t(u).
$$
对每一磁分量使用[活动切口方差微分](lattice-bath.md#连续的切口预测)。其 $W_e$ 梯度平方和在 $1\le\alpha\le2$ 积分后至多为二倍相邻预测损失。撤去报告记录时改用[有界的对数导数](entropy.md#对数导数有界的辅助记录)。在能量中选取 $E_u[h_{t,\alpha,u} Z_j^\pm\mid\sigma]$ 为系数，各实分量分别取值。此处 $Z_j^\pm$ 为前文辅助记录的两侧得分，与 $Z_u$ 无关。按条件独立性和得分的协方差上界，系数平方和期望至多
$$
      C E_u\operatorname{Var}(h_{t,\alpha,u}\mid\sigma)
                            \le C(v_t(u)-v_{t+K}(u)).
$$
于是
$$
        \int_1^2 \mathcal E_t^u(g_{t,\alpha,u})\,d\alpha
           \le C\left[v_t(u)-v_{t+1}(u)+
                          \frac{v_t(u)-v_{t+K}(u)}K\right].
$$
积分并用 (2) 得
$$
        2 Q_{t+K}\le V_t\le 2 Q_t,\qquad
        H_t\le C\left[Q_t-Q_{t+1}+\frac{Q_t-Q_{t+K}}K\right] .       \tag{3}
$$
故 (1) 给出[原来的指数递推 (8)](entropy.md#从熵到总变差)，推出匹配自由环的平均条件总变差趋零。若愿意将 (1) 中的 $C_t^*$ 直接换成对 $Y$ 平均后的比 $E_YV_t/E_YH_t$，对 (3) 先平均再递推即可，无须例外事件估计。

## 对应的微观响应

上述二次型用到的边微分有直接格点形式，
$$
   \partial_{W_e}h_{t,\alpha,u}
      =\sqrt{\beta\alpha}\,
                      \operatorname{Cov}_u(X,s_i\mid D_{t,\alpha})
$$
其中 $i$ 为切口负侧端点。故在 (3) 以前还可直接以这些协方差的平方和代替系数修正后的梯度。具体地，可用下式作 $H_t$ 的常数倍上界，
$$
   \int_0^\infty\int_1^2 E\!\left[
     E_u\sum_e \beta\alpha
        \|\operatorname{Cov}_u(X,s_i\mid D_{t,\alpha})\|_{\rm HS}^2
       +K^{-1}E_u\operatorname{Var}(h_{t,\alpha,u}\mid\sigma)
                        \ \middle|\ y\right]d\alpha\,du .
$$
它本身也满足 (3) 右端的同样上界，故允许在 (1) 中用它代替 $H_t$。这是单层上内端磁化的方差与邻边磁化响应的比较。没有要求各对响应同号。
