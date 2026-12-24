# 终止与继续的逐温度热响应

三维最近邻单位球面，$N\ge2$，$J$ 为有序集内任意紧区间。用[从场腿出发的开链](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md)。沿 $T$ 轴加齐次正场 $h$，$Y$ 为一根横轴。体积先取无穷，再撤场。以下使用[磁化导数](derivative.md)和[局部微分](local.md)，为研究推导，待复核。

## 所有位置一起计数

在有限偶周期图上，令 $K$ 为整图格边副本数，$\mathbb E^\circ$ 为从一枚有标记场腿出发、将起点平移到零的开链律，$\ell$ 为其步数，允许零步。给定开链的每个结束位置计一份，每个继续走步的位置按走步次数计数，**先合并所有位置再归一**。记相应的两种期望为
$$
       \mathbb E_{\rm end} F=\mathbb E^\circ F,\qquad
       \mathbb E_{\rm step} F=\frac{\mathbb E^\circ[\ell F]}
                                        {\mathbb E^\circ\ell}.
$$
写 $M_h=\mu_h T_0$，$b_h=\mu_h(T_0T_{\mathbf e_1}-Y_0Y_{\mathbf e_1})$，$h=0$ 用定向纯态，$\alpha=m/(6\beta b_0)$。则
$$
   \boxed{\qquad
        \lim_{h\downarrow0}\lim_{L\to\infty}
         (\mathbb E_{\rm end}K-\mathbb E_{\rm step}K)
                         =\beta (\log\alpha)' .
            \qquad}                                                \tag{1}
$$
这里在每个 $\beta\in J$ 成立，撤场收敛对 $J$ 一致。以 $E_j(x)=s_x\cdot s_{x+\mathbf e_j}$，$q=2N/(N-1)$，
$$
     \beta(\log\alpha)'=-1-(q-1)\beta m'/m
        -\frac\beta{b_0}\sum_{j,x}
          \operatorname{Cov}_{\nu_\beta}\left(E_j(x),
             T_0T_{\mathbf e_1}-Y_0Y_{\mathbf e_1}-q b_0 T_0/m\right),
                                                                  \tag{2}
$$
空间和绝对收敛。$m'$ 可由[零场不变频带](derivative.md#结论)求和。

确实有限图上以同名符号表示有限图量，有
$$
          \mathbb E^\circ\ell=\frac{6\beta b_h}{h M_h}.
$$
每枚起始场标签的平均密度是 $hM_h$，一条在开链上的无向边副本有两个可能的起始方向。该边上的开链副本数期望是 $\beta b_h$，用[删一份副本](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/anchor.md#一开链上的边副本)，两枚测试腿彼此相接的项由 $Y_0Y_{\mathbf e_1}$ 抵消。故
$$
      \mathbb E_{\rm end}K-\mathbb E_{\rm step}K
                  =-\partial_{\log\beta}\log\mathbb E^\circ\ell
                  =\beta\partial_\beta\log\frac{M_h}{6\beta b_h}.
$$
固定正场可在右端先取体极限，使用[固定窗的连接函数比较](cascade.md#体量与有限图)。$b_0$ 在 $J$ 上严格离开零，按[局部微分 (1)](local.md#结论)和[导数撤场 (2)](derivative.md#结论)取极限即得 (1)、(2)。

## 固定位置

令 $x$ 为任意固定的格点，$C_x,E_x$ 分别为在 $x$ 的继续次数与终止指标。再分别按这两项单独乘权归一，以下记下标 $C_x,E_x$。由[两种局部读数 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md#普通自旋的两个局部读数)，在每个 $\beta\in J$ 有
$$
     \lim_{h\downarrow0}\lim_{L\to\infty}
              (\mathbb E_{E_x}K-\mathbb E_{C_x}K)
                =\beta\partial_\beta\log
                      \frac{\nu_\beta(Y_0Y_x)}
                           {\beta\sum_{y\sim x}\nu_\beta(Y_0Y_x T_y)} .
                                                                  \tag{3}
$$
分子严格正，因为可以取一条固定格路将两枚 $Y$ 标签相连，再删去接触该路的边及场，余配分与原配分之比有正下界。分母也严格正。从 $T_y$ 测试腿的原图出发添加一条固定 $Y$ 路，接触其支撑的原副本数及场腿数有指数尾，未归一权的尾上界只依赖该路和温度紧区间。因 $M_h$ 一致离开零，可截断在固定重数以内而保留一半的 $T_y$ 权。用新增的最后编号副本按路配对即可，球面矩和阶乘的损失是常数。$x=0$ 时取原点直接配对即可。于是可对固定位置的两个读数分别用局部微分，得到 (3)。

(1) 用所有位置合并后的热响应，(3) 用固定位置。原单元[一个远点的温度积分](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md#一个点的温度积分)允许 $\sqrt h x\to z\ne0$。该情形中两种局部读数的支撑随场增大，(3) 没有断言其未积分导数的极限。

## 对假设中右端的约束

若一个有序分支有有限右端 $r$，则 $m(\beta)\to0$。由 $b_0\le m^2$ 得 $\alpha\to\infty$。从 (1) 的逐温度极限沿该分支积分，对每个固定内点 $a$，
$$
        \int_a^r\big(\beta(\log\alpha)'\big)_+\,\frac{d\beta}{\beta}
                                                           =\infty .
$$
该被积量在内部连续。尚未从 (2) 控制靠近右端的正部积分，特别是 (2) 的空间求和常数并不对所有有序点一致。
