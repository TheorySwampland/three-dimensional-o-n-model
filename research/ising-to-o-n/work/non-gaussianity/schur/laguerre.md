# 独立负源的增压与任意阶 Laguerre 消去

**研究推导，待复核。** 在[逐对自选单位](scale.md)的消去中，若初图中各对窗的单独增压已经接近高斯值，可用任意阶 Laguerre 多项式测试。误差进入指数的次数与所用阶数成正比。只需二点表的**非对角总和**，无需控制逐项开根号后的和。证明先沿一个方向添正源，逐次减去无关负源。

## 增压的下界

用[有向反平均值](report.md#结论)的有限图归一泛函 $\nu$，允许平衡角腿及可见实场。也可以取任意有限分量 $N\ge2$ 的零场铁磁球面图。给 $m$ 对非负窗，置
$$
  X_i=z_{f_i},\quad Y_i=\bar z_{g_i},\quad
  H_{ij}=\nu(X_iY_j),\qquad
  Z(a,b)=\nu\exp\left(\sum_i a_i X_i+\sum_i b_iY_i\right)
$$
及 $Z_i(t)=\nu\exp(t X_i+Y_i)$。由平衡，单对两种场的强度只通过乘积进入。对任意实 $a,b\ge0$，
$$
 \boxed{\quad
    \sum_i\log Z_i(a_i b_i)-\tfrac12\sum_{i\ne j}a_i b_j H_{ij}
        \le\log Z(a,b)\le\sum_{i,j}a_i b_j H_{ij}.
       \quad}                                                       \tag{1}
$$
第一项的损失还可改为 $\min_{\prec}\sum_{i\prec j}a_i b_j H_{ij}$，对所有全序取最小值。

确实，[反向源的比较 (4)](stripfield.md#两个反向源)的证明允许任意非负的正负源强度，给出 $\partial_{a_i}\partial_{b_j}\log Z\ge0$。同号混合导数非正，包括重复方向，可由同一实稳定逼近得到。故沿 $a$ 从零积分即得上界，零处导数为 $\sum_j b_j H_{ij}$。对下界，按任一固定次序逐个从零加到 $a_i$。在每次增量中，仅保留当前的负源 $b_iY_i$，由反向源比较，这使增量不增。现在增量的终值至少为 $\log Z_i(a_i b_i)$，因为配平后系数非负。初值至多为 $\sum_{j\prec i} a_j b_i H_{ji}$，用刚证的上界。相加并在次序及反次序间取优即可。

## 以大根和小根分别计费

下面归一成 $H_{ii}=1$。置
$$
       e_i=1-\log Z_i(1),\qquad
       \Delta=\sum_i e_i+\tfrac32\sum_{i\ne j}H_{ij}.
$$
则 $e_i\ge0$。当 $0\le a_i,b_i\le1$ 时写 $T=\sum_{i,j}a_i b_jH_{ij}$，有
$$
    T-\log Z(a,b)\le\Delta,\qquad
    \left|e^{-t\sum_i a_i b_i}Z(t a,b)\right|
                  \le\exp(C\Delta |t|^2)\qquad(t\in\mathbb C,\ |t|\ge1).
                                                                    \tag{2}
$$
第一式用 (1) 和 $v-\log Z_i(v)$ 在 $v\ge0$ 上不减，后者由同号二阶导数非正。第二式用[固定负源的同号稳定逼近](../reconnect/pin.md#钉点后的同号源)，$Z(t a,b)$ 是常数项为一、全部根实负、非负系数的多项式的紧一致极限。固定的平衡角表按[两源的齐次化](count.md#把计数保留在稳定式中)同样处理。对多项式 $\prod_l(1+t\lambda_l)$，$\lambda_l\ge0$，逐个使用
$$
    \log|1+t\lambda|-\operatorname{Re}(t)\lambda
       \le C |t|^2\,(\lambda-\log(1+\lambda)).
$$
当 $\lambda\le1$ 时用左端至多 $|t\lambda|^2/2$，较大的 $\lambda$ 用 $2|t|\lambda$。将右端求和后正好只用原点导数和一处的对数值。取极限，再用 $|T-\sum a_i b_i|\le\Delta$，得到 (2)。特别，孤立的大逆根只需付一次幂。

普通四点也可给出 $e_i$ 的上界。仍由实根逼近，
$$
          0\le e_i\le
              \tfrac12\left(1-\tfrac12\nu(X_i^2Y_i^2)\right).       \tag{3}
$$
因为 $\lambda-\log(1+\lambda)\le\lambda^2/2$，而二次逆根和为原点的负二阶对数导数。

## 最高系数

用普通 Laguerre 多项式
$$
         L_p(w)=\sum_{j=0}^p \binom pj\frac{(-w)^j}{j!}.
$$
对任意整数 $p\ge1$，当 $\Delta/m\le1$ 时有
$$
      \boxed{\qquad
      \left|\nu\prod_{i=1}^m L_p(X_iY_i)\right|
                        \le \left(Cp\,\Delta/m\right)^{pm/2}.
      \qquad}                                                       \tag{4}
$$
允许在总量 $\Delta$ 中加入任意正余量，故只需考虑 $\Delta>0$。

取 $e^{-t\sum_i a_i b_i}Z(t a,b)$ 的 $t^{pm}$ 系数。它分别是关于 $a,b$ 的 $pm$ 次齐次多项式。由 (2) 在 $|t|=(pm/\Delta)^{1/2}$ 上作 Cauchy 估计，实单位立方体上的上界为
$$
                         (C\Delta/(pm))^{pm/2}.
$$
在 $[0,1]^{2m}$ 上总次数至多 $2pm$ 的多项式，每个总次数为 $2pm$ 的单项系数都至多为该上界乘 $4^{2pm}$。逐坐标代入 $(1+\cos\theta)/2$，取该多重指标的 Fourier 系数即可，因为没有更高总次项干扰。这里要取 $\prod_i a_i^p b_i^p$。按指数展开，系数恰为
$$
        \nu\!\left[\prod_i\sum_{j=0}^p
              \frac{(-1)^{p-j}(X_iY_i)^j}{(p-j)!(j!)^2}\right]
                     =\frac{(-1)^{pm}}{(p!)^m}
                                   \nu\prod_i L_p(X_iY_i).
$$
恢复阶乘后即得 (4)。

在[有辅助腿的镜像平方](scale.md#镜像平方)中同样可用。若再有 $q$ 对辅助窗 $(X'_j,Y'_j)$，把两点表扩成全表，令 $\Delta'$ 是原 $\Delta$ 加上至少有一个指标为辅助窗的所有二点之和的两倍。则 $n=pm+q$，$\Delta'\le n$ 时，
$$
  \left|\nu\left[\prod_{i=1}^m L_p(X_iY_i)
                         \prod_{j=1}^q X'_jY'_j\right]\right|
                 \le (p!)^m (C\Delta'/n)^{n/2}.                   \tag{5}
$$
只须在 (2) 的指数补偿里仍只减原来 $m$ 对，增压下界丢去辅助窗，余量由 $\Delta'$ 支付。取 $t^n$ 时对各辅助变量只取一次。特别地，$q=2a$ 为两份辅助腿，分别除以 $1+a$，恢复尺度要乘 $(1+a)^{4a}$，这正是[选表的平方估计](catalog.md#同一个正转移)已经允许的因子。

## 另一份有荷记录上的常数项

现在 $\mu$ 是另一份同类归一泛函，同一表不要求在 $\mu$ 下对角为一。若有 $d_i>0$，使
$$
          D_{ij}=\left(d_i\mu(X_iY_j)/d_j\right)^{1/2}
$$
的行和、列和（含对角）都至多 $\eta/p$，其中 $\eta$ 为[保留常数项 (2)](../splice/gauge.md#在另一张表上保留常数项)的绝对常数，则
$$
                 \mu\prod_i L_p(X_iY_i)\ge 2^{-pm}.                \tag{6}
$$
事实上 $L_p(w)=\prod_{j=1}^p(1-\rho_j w)$，$\rho_j>0$，$\sum\rho_j=p$。实正根可由 Rodrigues 公式
$L_p=e^w(d/dw)^p(e^{-w}w^p)/p!$ 分部积分，得到在 $[0,\infty)$ 按 $e^{-w}$ 的正交性，再用变号点个数。把第 $i$ 对重复 $p$ 次，正腿取 $d_i\sqrt{\rho_j} X_i$，负腿取 $\sqrt{\rho_j}Y_i/d_i$。于是开根号的行和、列和至多
$$
       (\eta/p)\max_j \rho_j^{1/4}
                            \sum_l\rho_l^{1/4}\le \eta p^{1/4}.
$$
为去掉末尾的 $p^{1/4}$，可不用逐行最大值，而按正向量检验。具体地，在引文的证明中，需控制 $M M^{\mathsf T}$ 的正向量上界，其中 $M$ 为重复后的开根号矩阵。其算子范数至多
$$
         \|M\|_{\rm op}
             \le \|D\|_{\rm op}\sum_j \sqrt{\rho_j}\le \eta .
$$
在[沿负射线的比较 (5)](../slow/array.md#实稳定多项式的一项微分界)中，逐项根号 Hessian 的起点由 $M M^{\mathsf T}$ 逐项支配，故算子范数至多 $\eta^2$。对称非负矩阵的算子范数逐项单调。于是同一积分比较给该范数至多 $\eta^2/(1-s\eta^2)$，$0\le s\le2$。该段配分无零，余下的特征值平移及独立符号平均不变，即得 (6)。事实上只要求 $\|D\|_{\rm op}\le\eta/p$。

## 适用范围

取三维零场最近邻全格的[指定周期极限](../../continuity/sphere.md)，任意固定有限 $N\ge3$。若在方差单位下每个标度子列极限都满足 Wick 四点，则在任何一列**预定**同尺度光滑正窗上，只要归一前两窗方差有界且交叉二点有正下界，对角重归一后的 (3) 右边就趋零。这里对一对共用同一个大尺度，不同对可在不同尺度。只取有限套定标形状并让最小尺度趋于无穷，就可取一致的误差界。

于是对这样的 $k$ 份预定对及其镜像，若归一非对角行和与辅助窗条件如[逐对自选单位 (1)](scale.md#结论)用 $\delta$，则在 (3) 误差小于 $\delta$ 后，[随机选表](catalog.md)的镜像二范数一步可对这些**窗本身**用 $(C_p\delta)^{p|J|/2}$。确实 (5) 取 $m=2|J|,\ q=2a$，$\Delta'\lesssim\delta m+1$，再开根号，按引文先取 $a\le C k/\log(2+k)$，$\lvert J\rvert\gtrsim k$。在给定记录上满足 (6) 的子表就可受此检验。

[中值取样](forest.md)只保证一份小盒内有固定正比例的高点或低点，分档证明因而还要在每盒里**抽点**。抽出的单点腿未必满足 (3) 的小误差。直接用 (4) 替换[相对幂证明](relative.md)里的单点项，会失去这一前提。
