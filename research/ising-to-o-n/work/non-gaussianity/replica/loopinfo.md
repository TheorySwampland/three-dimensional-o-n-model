# 高斯报告的互信息与真空圈同时命中两区的次数

**研究推导，待复核。** 先取任一有限零场铁磁单位球面图，$N\ge2$。下文把全分量报告的互信息拆成无色真空圈和一个由条件协方差给出的差。该差在两块小剂量报告上一般不能丢。对真实自旋层的全剂量，尚未从分解得到一致的互信息上界。

## 有限图恒等式

取[原始真空圈表](../insert/sample.md#真空圈的大小)，包括零步圈。写 $T_i^\gamma$ 表各圈在 $i$ 的实际停留，逐点有 $\sum_\gamma T_i^\gamma=1$。给出全部实轴的高斯报告
$$
                     Y_i(t)=\sqrt{t_i}\,s_i+\xi_i ,
$$
其中 $\xi_i$ 是彼此独立的 $N$ 维标准正态，对无报告点置 $t_i=0$。定义
$$
 \begin{aligned}
       L(t)&=\mathbb E\sum_\gamma
                    \big(1-e^{-t\cdot T^\gamma/2}\big),\\
       D(t)&= L(t)-I(s;Y(t)).
 \end{aligned}
$$
$L(t)$ 有限，因各点总时间为一。$D$ 逐坐标不减，$D(0)=0$。若 $t,u$ 支撑互不相交，两组报告使用独立噪声，则
$$
 \boxed{\quad
   I(Y(t);Y(u))
       =\mathbb E\sum_\gamma
            (1-e^{-t\cdot T^\gamma/2})(1-e^{-u\cdot T^\gamma/2})
                   +D(t+u)-D(t)-D(u) .
        \quad}                                                     \tag{1}
$$
精确自旋的情形可令非零坐标同趋无穷，此时第一项就是同时命中两个支撑的圈数的期望。有限图中这份期望有限，不包括任何零步圈。末三项只合并取极限。

确实，在给定报告后的实向量场中，写 $K^\circ_{ii}$ 为一对标准实坐标 $s_i^a$ 的普通根闭迹质量，不允许接向场腿。按[噪声后的一条路 (2)](../../continuity/noisy-path.md#一条带削弱参数的路)，
$$
    N\mathbb E K^\circ_{ii}
                  =\mathbb E\sum_\gamma T_i^\gamma e^{-t\cdot T^\gamma/2}.
$$
这里对右边开根，$N/2$ 倍含 $\sqrt2$ 的普通闭迹即为左边单位，零步也一样。在高斯报告中逐坐标微分互信息，得到
$$
           2\partial_{t_i}D(t)
           =\mathbb E\left[
                 N K^\circ_{ii}
                    -\operatorname{tr}\operatorname{Cov}(s_i\mid Y(t))
                     \right]\ge0.                                  \tag{2}
$$
微分式可用[布朗报告的创新公式](noise.md#补足间隙时的高阶估计)于输出对标准噪声的相对熵，再从 $t_i\mathbb E|s_i|^2/2$ 减去。末步是[实向量场比较](../../continuity/real-wick.md#被标记的一条路)。两组报告给定自旋后独立，信息链式法则及 $L$ 的定义给出 (1)。取精确报告时上界用数据处理，下界用报告除以各自噪声放大参数后的弱收敛及相对熵下半连续性。

## 单份圈数不足以作一般上界

取含 $l\ge1$ 条边的链，每条耦合为 $\epsilon>0$，两端为 $a,b$。固定 $l,N$，令 $\epsilon\downarrow0$，有
$$
 \begin{aligned}
       I(s_a;s_b)&\sim \frac N2(\epsilon/N)^{2l},\\
       \mathbb E\#\{\gamma:\gamma\ni a,b\}
            &\sim\frac{N+2}2
                            \left(\frac{\epsilon^2}{N(N+2)}\right)^l .
 \end{aligned}                                                      \tag{3}
$$
两者之比可任意大。第一式由单步转移相对于均匀球面为 $1+\epsilon x\cdot y+O(\epsilon^2)$，减去常数投影后作 $l$ 次幂。因 $\int xx^{\mathsf T}=I/N$，两端密度为 $1+N(\epsilon/N)^l x\cdot y+O_l(\epsilon^{l+1})$ 一致成立，积分密度乘对数即得。

第二式中，连接两端的闭圈在每条边上至少要有两个副本。最低项每边恰好两个，权为 $(\epsilon^2/(2N))^l$，可从端点逐次积分点积平方得到。给定这些副本，在每个内顶点有一份把两侧各自配回的配对、两份交叉配对。每个配回恰增加一个无色圈，故它的相对权为 $N$，两份交叉各为一。只有所有内顶点都交叉时才有一条圈同时碰到两端。因此再乘 $(2/(N+2))^{l-1}$，即为 (3)。高次余项由固定有限图的绝对收敛和总圈数至多为非零步总数控制。

## 牛顿纪录上差项的值

取三维最近邻，固定有限整数 $N\ge3$，先在[周期磁化率端点](../../continuity/endpoint.md)取热力学极限。假设 W、[可积二荷牛顿纪录](../plateau/selector.md)，并取子列使
$$
                     c_R=\frac{b_R}{\sqrt2\,g_R}\longrightarrow c .
$$
对不交支撑的两枚非负光滑紧支窗 $v,w$，用格点剂量
$$
       t_i=\frac{2v(i/R)}{R^3g_R},\qquad
       u_i=\frac{2w(i/R)}{R^3g_R}.
$$
记 $\mathcal G$ 为在共同大盒上的牛顿算子，核为 $G(x,y)=|x-y|^{-1}$。置 $K(v)=\sqrt{v}\,\mathcal G\sqrt{v}$，并写
$$
 \begin{aligned}
  J(v,w)&=\frac N2\big[
      \log\det{}_2(I+K(v))+\log\det{}_2(I+K(w))
                               -\log\det{}_2(I+K(v+w))\big],\\
  \log\det{}_2(I+K)&=\sum_j(\log(1+\lambda_j(K))-\lambda_j(K)).
 \end{aligned}
$$
牛顿核平方局部可积，故这些量有限。则
$$
 \boxed{\begin{aligned}
           I(Y(t);Y(u))&\longrightarrow J(v,w),\\
     \mathbb E\sum_\gamma(1-e^{-t\cdot T^\gamma/2})
                         (1-e^{-u\cdot T^\gamma/2})
                      &\longrightarrow J(cv,cw),\\
          D(t+u)-D(t)-D(u)&\longrightarrow J(v,w)-J(cv,cw).
 \end{aligned}}                                                     \tag{4}
$$

第一式用[整盒报告](noise.md#结论)的相对熵收敛，把信号换成协方差匹配的高斯。空间剂量不均时由共同较大剂量的报告再逐点加噪，误差仍趋零。对两份边缘与联合密度，真实熵与高斯熵之差正是相对该高斯的相对熵。三次相减，普通迹的一阶项抵消，得到正则化行列式。格点协方差核按 $R^{-3}$ 体积元在 Hilbert–Schmidt 范数趋于牛顿核，见[白噪声的平方可和逼近](../plateau/white.md#负次密度矩)。正则化对数连续，也可用
$$
            \log\det{}_2(I+K)
                =-\int_0^1 a\operatorname{tr}[K^2(I+aK)^{-1}]\,da
$$
直接传递。

第二式用每枚圈的空间占用 $\tau_\gamma=T^\gamma/(R^3 b_R)$。其指数的参数为 $(b_R/g_R)v$ 和 $(b_R/g_R)w$。被积函数先提出 $\tau_\gamma(v)\tau_\gamma(w)$ 后余因子有界连续，可在共同大窗二次权下取极限，用[逐圈占用 (1)](../saturation/loop/palm.md#指定真空表)。更具体地，
$$
   (1-e^{-b x})(1-e^{-b y})
        =xy\int_0^b\!\int_0^b e^{-a x-a' y}\,da\,da',
                   \qquad b=b_R/g_R .
$$
所以只须用两枚不同的时间标记。参考侧的无根圈强度为 $N/2$，势核为 $\mathcal G/\sqrt2$。按[圈迹公式](../saturation/loop/process.md#一个参考计算)，每个 $v$ 插入收取 $\mathcal G/\sqrt2$ 的一份，$w$ 也一样。故上述积分等于 $J(cv,cw)$。这也可先在小剂量用迹级数，再按正剂量下的预解式积分两次。最后一行由 (1) 即得。

若 $c=0$，第一项互信息对两枚非零窗仍有严格正极限，而相应圈数项趋零。确实取两个实测试的非零交叉协方差即可。这里的 $c=0$ 只用作允许的子列条件。即使有 (4)，也没有在格距极限中把 $v,w$ 同时放大到精确报告。
