# 给定无向重数后，重配迹占据的误差核

**有限图推导，待复核。** 沿用[两次占据公式](clock.md)，零场 XY，$p=1,P=0$。从两份物理源 $a-b,0$ 的有向流取合并的无向边重数 $m$，每份均按真空配分归一。给定 $m$，红加蓝和红减蓝的两个定向相互独立，都在散度 $a-b$ 的定向中均匀。再各自独立作均匀配对并加入实际时间。两条重配迹的时间表记为 $T,\widetilde T$。总测度为 $G_{ab}$，积分记作 $E_{ab}$，只读 $m$ 时也用此记号。两端都用 $f$ 加权时写 $E_{ff}$。

## 两种路径的条件投影

令 $N_h(m)$ 为散度 $h$ 的定向数，置
$$
     p_i(m)=\frac{N_{a+b-2i}(m)}{N_{a-b}(m)}.
$$
只在分母正的重数上计算。以 $\gamma$ 表一条重配迹，$\omega$ 表在第一份物理流上单独均匀配对的普通桥。则
$$
 \boxed{\quad
      \Pr(i\in\gamma\mid m)=2 E[T_i\mid m]=p_i(m),\qquad
      \Pr(i\in\omega\mid m)=p_i(m)^2.
        \quad}                                                       \tag{1}
$$
首项由[拆点计数](../../switch/identity.md#拆点与一次访问)。已访点的已用时间在给定重数后仍条件均匀，见[回返段分配](palm.md#一个精确积分)中 $d=1$ 的情形。末式也可保持同一重数来算。只在红流上拆开 $i$，对普通桥反向末段，去掉该点配对得到 $a+b-2i$，蓝流继续为真空。由[双定向计数](../../switch/identity.md#定向数)，前后两次可选定向总数分别为 $N_{a-b}(m)^2,N_{a+b-2i}(m)^2$；没有改变 $m$。

## 两个方向的差

定义
$$
       V_{ab}(i,x)=\tfrac12 E_{ab}
              [(T_i-\widetilde T_i)(T_x-\widetilde T_x)].
$$
对任意固定端 $a,b$，这是 $i,x$ 的半正定核。对每一对固定位置 $i,x$，它又是 $a,b$ 的半正定核；更精确地，对任意实窗 $f$，
$$
 \boxed{\qquad
     \tfrac1{12} H_{ii;xf}^2
        \le V_{ff}(i,x)
        \le \tfrac12 G_{ix} W_{xi;ff}.
       \qquad}                                                      \tag{2}
$$
确实由 (1) 及[同一重图的两标公式 (4)](../../switch/identity.md#拆点与一次访问)，
$$
      4 E_{ab}[T_i\widetilde T_x]=E_{ab}[p_i(m)p_x(m)]
                            =G_{ix}H_{ix;ab}.
$$
故 $V_{ff}=M_{ff}-G_{ix}H_{ix;ff}/4$，用[两时公式 (1)–(2)](clock.md#对称部分)即得 (2)。这是对两种分组各自的结论，不要求任意两指标张量上的半正定性。

两种均匀配对也可在同一个 $\alpha$ 定向上重抽，或只重抽实际时间。沿用上述 $1/2$ 系数，给定端点后按任一实权表取差的平方积分，均不超过 (2) 对应的二次型。因为条件方差在进一步读数后只会平均减小。这里没有断言进一步条件化后的非对角元逐项减小。

## 每张表一次误差

在[两时估计](clock.md#允许看过标记位置再选外窗)的 $E,n,X,\Delta,h(L)$ 上，对任一实窗 $f$ 满足 $|f|\le\mathbf1_E$，有
$$
   \frac1{n X^3} \sum_{i,x\in E} V_{ff}(i,x)
        \le C\big(L\Delta+h(L)\big) .
$$
这是由 (2) 直接按 $G_{ix}\le L X/n$ 分割。特别若 $f\ge0$，在 $E$ 上给定任一分割 $E=E_1\sqcup\cdots\sqcup E_N$。各块测试值可以在读完全部重数后选定，甚至可看过实际开迹。若 $|v_j|\le1$，则
$$
  \boxed{\quad
  \frac1{nX}\,E_{ff}\sup_{|v_j|\le1}
     \left|\frac1X\sum_{j=1}^N v_j\sum_{i\in E_j}
                         \big(T_i-p_i(m)/2\big)\right|^2
      \le C N\big(L\Delta+h(L)\big).
       \quad}                                                       \tag{3}
$$
只须用 $N$ 倍的逐块平方和，再由 (2) 的**平均后**逐项非负，把同块和放大为全和。不要求每张重图的条件协方差逐项非负。

## 连续测试的统一性

在三维自由临界方盒以 $R$ 缩小位置，若全部普通历史有指数 $0<\sigma<3$，按[两时估计](clock.md#允许看过标记位置再选外窗)取 $\varepsilon=\Delta^{\sigma/3}$。对系数 $v$ 的上确界可改为 $\|v\|_{C^\tau}\le1$ 的所有实函数，$0<\tau\le1$，则
$$
 \frac{1}{nX}\,E_{ff}\sup_{\|v\|_{C^\tau}\le1}
  \left|\frac1X\sum_i v(i/R)\big(T_i-p_i(m)/2\big)\right|^2
                       \lesssim \varepsilon^{2\tau/3}.
                                                                    \tag{4}
$$
这里 $\tau$ 范数为上确界加 Hölder 半范数，$\tau=1$ 用 Lipschitz 半范数。以下估计先在大自由盒用全格正上盖，再对盒穷竷取上极限。

事实上对直径 $O(r)$ 的二进格块，同时有同块方差总和的归一化上界 $C r^\sigma$，只要求 $R^{-1}\le r\le1$。由 (2)，$V_{ff}(i,x)\lesssim X^2 G_{ix}$，在 $|i-x|\lesssim rR$ 求和即可。分层逼近 $v$，相邻两层的增量在每个边长 $r$ 的格块上为常数且至多 $C r^\tau$。在 $(nX)^{-1}E_{ff}$ 的二阶范数下，各层上确界的费用至多
$$
                 C r^{\tau-3/2}\min(\sqrt\varepsilon,r^{\sigma/2}).
$$
到 $r_*=\varepsilon^{1/3}$ 为止用第一项求和，总计至多 $C\sqrt\varepsilon\,r_*^{\tau-3/2}\le C r_*^\tau$。其余层直接用剩余一致误差 $C r_*^\tau$ 乘两张正时间表的总质量；由[两次占据 (2)](clock.md#对称部分)及条件 Jensen，这两个归一化质量的二阶范数有统一上界。若 $r_*<1/R$，取到格点分开为止，便没有剩余误差。平方得 (4)。
