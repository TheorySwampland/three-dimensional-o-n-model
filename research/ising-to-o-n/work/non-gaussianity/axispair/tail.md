# 一张首根表上的两个正窗与高斯背景

**研究推导，待复核。** 同[首根分裂界](pencil.md#结论)的任意有限零场铁磁球面图，整数 $N\ge2$，实轴二点 $V$。固定非负窗 $f$，$\lambda=\gamma(f,f)>0$，取
$$
       \sigma=\left(\sum_{j\ge2}\gamma_j(f,f)^2\right)^{1/4},
       \qquad u(g)=\frac{\gamma(g,f)}{\sqrt\lambda},
       \qquad B(g,k)=V(g,k)-\gamma(g,k)\ge0 .
$$
$B$ 是保留全部小根和可能的一次指数得到的一次量，不预设双线性。这里不需要活动端。

## 结论

对任意 $\delta>0$，存在 $C_\delta<\infty$，在 $0\le g,k\le f$ 上有
$$
 \boxed{\begin{aligned}
      \min(u(g),u(k))>C_\delta\sigma
       &\quad\Longrightarrow\quad
            u(g)u(k)\le(16+\delta)\,B(g,k),\\
      u(g)u(k)&\le(16+\delta)\,B(g,k)
                           +C_\delta\sigma\min\{\sqrt\lambda,u(g)+u(k)\}.
 \end{aligned}}                                                     \tag{1}
$$
第二行直接由第一行及 $0\le u(g),u(k)\le\sqrt\lambda$。核心是比较两窗各自的 $u$ 与 $\sigma$，即使两窗方差远大于各自的 $u^2$ 亦然。

## 在正源上一致提出两份对角量

若首行失败，取一列图及窗，使 $l=\min(u(g),u(k))>0$，$\sigma/l\to0$，且
$$
          c=\lim B(g,k)/(u(g)u(k))\le 1/(16+\delta)
$$
沿进一步子列存在。取 $g_0=g/u(g),\ k_0=k/u(k)$。由[首根分裂界 (1)](pencil.md#结论)，
$$
   \gamma(g_0,k_0)\to1,\qquad V(g_0,k_0)\to 1+c .
$$
对任意固定 $t>0$ 和 $x>0$ 写
$$
       p=\frac t{\sqrt2}(x g_0+k_0),\qquad
       q=\frac t{\sqrt2}(x^{-1} g_0+k_0).
$$
这两窗被 $C_{t,x} f/l$ 支配，故由[逐根单调 (4)](spike.md#由同轴恢复两轴)有
$$
          \sum_{j\ge2}\gamma_j(p,q)^2
                  \le C_{t,x}^4\,\sigma^4/l^4=o(1).
$$
由[首根的两项和 (5)](spike.md#由同轴恢复两轴)，把 $\gamma(p,q)$ 分两次拆开，总误差为 $O_{t,x}(\gamma_2(f,f)/l^2)=o(1)$。首根分裂界也给两份 $\gamma(g_0,g_0),\gamma(k_0,k_0)$ 均趋一。于是
$$
        \gamma(p,q)=\frac{t^2}2(2+x+x^{-1})+o(1).
$$
用负根乘积，除第一根外的全部对数换成一次项，所付误差至多是相应倒根平方和的一半。故
$$
 \begin{aligned}
      A_t(x)&=
          e^{-t^2(V(g_0,g_0)+V(k_0,k_0)-2)/2}\, Z(p,q)\\
      &\longrightarrow
          e^{t^2 c(x+x^{-1})/2}\big(1+t^2(2+x+x^{-1})/2\big).
 \end{aligned}                                                       \tag{2}
$$
这里的对角两点可以发散。先在正实轴提出它们，才能恢复全部实角。

## 在反向场前读二阶导数

$A_t(x)$ 在 $\mathbb C\setminus\{0\}$ 全纯，Laurent 系数非负，故由 (2) 在任意正实紧环的两个半径上的界得正规族。极限公式延至穿孔平面，并有各阶导数的局部一致收敛。取 $x=e^{\mathrm i\theta}$，有
$$
      \log\frac{A_t(1)}{A_t(e^{\mathrm i\theta})}\longrightarrow
                   c t^2 (1-\cos\theta)
                     +\log\frac{1+2t^2}{1+t^2(1+\cos\theta)} .
$$
右端即[反向角附近的计算](spike.md#反向场附近的选择)中 $a=1$ 的函数。由[实角曲率 (6)](spike.md#实角二阶导数)取 $\theta=\pi-\sqrt6/t$ 后送 $t\to\infty$，得 $c\ge1/16$，矛盾。这一步在每个固定 $t$ 已传递到极限以后才增大场强。
