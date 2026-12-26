# 从短距物质流的局部平方恢复热场

**研究推导，待复核。** [实际共同短距律](../gauge/joint.md#结论)给出同一布朗闭桥 Poisson 测度上的占时 $T_*$ 和有向积分 $K_*$。这里证明更强的可测性。记 $\mathcal N$ 的强度为 $\Lambda$，$\widetilde{\mathcal N}=\mathcal N-\Lambda$，沿用[回路的单位制](../gauge/soup.md#结论)，特别每一坐标单位时间方差为一。

## 局部公式

取 $\sigma\ge0$ 光滑，支在环带 $1<|p|<2$ 内一小开球，$\int\sigma(p)\,dp=1$。在球上取光滑实单位向量 $n(p)\perp p$，例如固定向量横向投影再归一。对实 $a\in C_c^\infty(\mathbb R^3)$ 和 $R>0$，置
$$
      b_{R,p}(x)=n(p)\,a(x)e^{iRp\cdot x}.
$$
流对复测试按线性延拓。在联合律中
$$
   \boxed{\quad
      \int \sigma(p)
       \left(|K_*(b_{R,p})|^2-E|K_*(b_{R,p})|^2\right)\,dp
                          \ \longrightarrow\ T_*(a^2)
                                      \quad\text{于 }L^2,\quad R\to\infty.
    \quad}                                                         \tag{1}
$$
故每个开集内的 $T_*$ 都由同一开集中的 $K_*$ 可测地确定。确实对 $f$ 作极化，取同一开集内紧支 $a$ 在 $\operatorname{supp} f$ 邻域为一，$af=f$。积分在固定 $R$ 还可用有限和均方逼近，利用[固定阶矩连续性 (3)](../gauge/joint.md#两份联合律)。恢复式是短距极限的命题，不将 $R$ 与原格距联动。


## 不同回路的项

写 $\Phi_b=\int_\gamma b\circ d\gamma$，$O_f=\int f(\gamma(s))\,ds$。在补偿 Poisson 积分的乘积中，同一跳给出
$$
                     \int|\Phi_b|^2d\widetilde{\mathcal N}
$$
和期望常量，余下为两个不同跳的二阶补偿积分。先在有限强度集展开乘积，再以 $L^2$ 逼近，所需四次可积性见下节。对 $b=b_{R,p},d=b_{R,q}$，余下二阶项彼此的协方差为
$$
            |E K_*(b)K_*(d)|^2+
            |E K_*(b)\overline{K_*(d)}|^2 .
$$
可从两个不同跳的两种配对直接得到。按[流二次型](../gauge/connection.md#结论)，每份平方根至多
$$
              C_m (1+R)(1+R|p\pm q|)^{-m}.
$$
事实上 Fourier 代表是以 $Rp,Rq$ 为中心的 Schwartz 函数，乘子范数至多 $C|\xi|$。故积分后方差为 $O(R^{-1})$。只剩下在 $L^2(\Lambda)$ 证明
$$
      G_R(\gamma)=\int\sigma(p)|\Phi_{b_{R,p}}(\gamma)|^2\,dp
                        \longrightarrow O_{a^2}(\gamma).           \tag{2}
$$

## 时长的两端

记 $X$ 为从 $x$ 至 $x$、时长 $t$ 的标准桥。把桥分为两半，第二半反向，在每一半用相对于从 $x$ 出发的布朗运动的有界密度。因 $p\cdot n(p)=0$，转为 Itô 积分时只多漂移 $\frac12(n(p)\cdot\nabla a)e^{iRp\cdot X}$，上界不随 $R$ 增大。

取包含支撑的固定球 $D$。在布朗运动一半上，由四次鞅不等式，线积分四次矩由常数乘 $O_{\mathbf1_D}$ 二次及四次矩控制。对 $l=2,4$，这些占时矩按起点积分至多
$$
           C_l\min(t^l,t).
$$
第一个界为 Jensen。第二个界将访问时刻排序，第一枚按起点积分，余下每枚代价至多 $\sup_z\int_D (2\pi|z-y|)^{-1}dy$，第一时刻的选择最多付 $t$。因此
$$
      \int dx\, E^{\rm br}_{x,t}
         \big[|\Phi_{b_{R,p}}|^4+|O_{a^2}|^2\big]
                             \le C\min(t^2,t) .
$$
乘 $t^{-5/2}dt$ 后在两端可积。对时长紧段，起点趋于无穷的尾也可统一略去，因进入 $D$ 需大位移，同样的八次矩在固定时段一致有界。故只需对各固定 $x,t$ 在桥的均方中证明 (2)。

## 一条桥

写 $dX_s=dW_s+v_s ds$，$v_s=(x-X_s)/(t-s)$，$\|v_s\|_l\le C_l(t-s)^{-1/2}$。令
$$
   M_{p,s}=\int_0^s b_{R,p}(X_u)\circ dX_u,\qquad
   L_{p,s}=\tfrac12(\nabla\cdot b_{R,p})(X_s).
$$
有 $dM_{p,s}=b_{R,p}(X_s)\cdot dX_s+L_{p,s}ds$。Itô 乘积给
$$
   G_R-O_{a^2}
       =2\operatorname{Re}\int_0^t
           [A_s\cdot dX_s+B_s\,ds],
$$


其中
$$
   A_s=\int\sigma(p)\overline{M_{p,s}} b_{R,p}(X_s)dp,\qquad
   B_s=\int\sigma(p)\overline{M_{p,s}} L_{p,s}dp.
$$
交换 $p$ 积分与鞅积分由固定 $t$ 上有界的二阶矩即可，漂移用其可积范数。

证明对 $0<s<t$，$A_s,B_s\to0$ 于四阶均值，且其四阶范数对 $s,R$ 一致有界。定义矩阵
$$
             Q_R(z)=\int\sigma(p)\,n(p)n(p)^{\mathsf T} e^{iRp\cdot z} dp .
$$
它有界，在 $z\ne0$ 处趋于零，且逐行散度为零。将 $M_{p,s}$ 中的积分按反向桥 $\widehat X_u=X_{t-u}$ 读取，$\widehat X_{t-s}=X_s$ 在起读时已经知道。于是
$$
    A_s=-a(X_s)\int_{t-s}^{t}
                Q_R(X_s-\widehat X_u)a(\widehat X_u)\circ d\widehat X_u ,
$$
$B_s$ 在同一向量积分左乘 $-\nabla a(X_s)^{\mathsf T}/2$ 即得。转为反向 Itô 积分时矩阵导数因零散度消失。对 $t-s<u<t$ 几乎必然有 $\widehat X_u\ne X_s$。对鞅项用四次鞅不等式和有界收敛，漂移项用 Minkowski 及反向漂移的可积四阶范数，得所述结论。这一步用 Stratonovich 的反向性质，反向后仍以桥本身的自然滤过积分。

回到正向公式，由 Itô 等距、$\|A_s\cdot v_s\|_2\le\|A_s\|_4\|v_s\|_4$ 和支配收敛，得到 (2)，从而得到 (1)。
