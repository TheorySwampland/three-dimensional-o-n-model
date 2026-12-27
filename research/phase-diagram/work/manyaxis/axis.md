# 不带额外下界的单轴绝对值也有共同转动的指数尾

**研究推导，待复核。** 三维最近邻零磁化点，$N\ge3$。用[有限总量的角势](field.md)及[四轴交换中的独立化](hinge.md#共同角速度的指数矩)。选任一三维坐标块 $W$，给出其完整外投影 $\mathcal O$，令 $t_i=|\Pi_W s_i|^2$。在 $W$ 中选正交单位向量 $a,b$，记
$$
          \ell_i=\log |a\cdot s_i|,\qquad
                         \ell_i'=\log|b\cdot s_i| .
$$
取 $S,n,L,\delta,R$ 如[有向费用](hinge.md)。若
$$
                (\log R)^2\ge C L(1+\log(1/\delta)),
$$
则对任意固定 $\epsilon>0$，在足够大的偶周期上，除 $\mathcal O$ 的概率至多 $e^{-R^c}$ 的部分，**同时**对所有只读 $S$ 的 $0\le f\le1$、$\|\nabla f\|_1\le1/\delta$、$\|\nabla f\|_\infty\le1/R$ 的 Lipschitz 测试，有
$$
       \boxed{\qquad
        \Pr\{|f(\ell)-f(\ell')|>\epsilon\mid\mathcal O\}
                                                \le e^{-R^c}.
             \qquad}                                               \tag{1}
$$
不要求单调性。允许测试及额外逐点偏移 $d_i\ge0$ 在读出 $\mathcal O$ 后选择，把输入改为 $\tfrac12\log(d_i+(a\cdot s_i)^2)$，另一端同样。确实此变换关于原对数坐标为一阶 Lipschitz。也允许任意固定转角代替直角。

## 三维块内的符号和圆周

固定 $\mathcal O$ 后把 $W$ 内长度归一，普通边为 $J'_{ij}=\beta\sqrt{t_it_j}$。写三分量为
$$
               \sigma_i\sqrt{x_i},\qquad
             \sqrt{1-x_i}\,(\cos\theta_i,\sin\theta_i).
$$
于是 $\ell_i=\tfrac12\log(t_i x_i)$。给定全部 $x$ 后，第一轴符号与后两轴圆周条件独立。圆周的实际半径仍为 $\sqrt{t_i(1-x_i)}$。取[加权角平均 (4)](field.md#加权角平均)在此平面、点集 $S$ 上的好表事件。按条件概率取 Markov，除去指数小的 $\mathcal O$ 后，其条件坏表概率至多 $e^{-R^{c_0}}$，缩小幂次即可。

对三维块内的真实条件图用[有界的辅助变量](reflect.md#有界的独立化)，记 $z$ 为全部边辅助变量，$F(z)=E[f\mid z,\mathcal O]$。给出 $z$ 后各点独立，$x_i$ 的密度与 $\operatorname{Beta}(1/2,1)$ 一致可比。故对数坐标仍有一致 Poincaré 常数。[指数平分](hinge.md#条件表和一份测试)给
$$
                \Pr\{|f-F|>\epsilon/4\mid\mathcal O\}
                                   \le C_\epsilon e^{-c_\epsilon\sqrt{R\delta}} .
$$

## 处理单轴的零点

第一轴与第二轴共同转动，形式上的对数导数为
$$
                         b_i=\sigma_i\sqrt{(1-x_i)/x_i}\cos\theta_i .
$$
此处 $1/\sqrt{x_i}$ 连一阶矩都可能无穷。先将输入改为
$\ell_i^{(\eta)}=\tfrac12\log(t_i(x_i+\eta))$，$\eta>0$。实际角速度变为 $b_i x_i/(x_i+\eta)$。在给定 $z,x,\mathcal O$ 后，逐点将 $\sigma_i$ 反号，密度差至多 $C\sqrt{x_i}$，故
$$
    \bar b_i=E[b_i\mid z,x,\mathcal O]\quad\text{满足}\quad
                           |\bar b_i|\le C .
$$
这里表示先在每个 $x_i>0$ 上按方向的概率核积分。正则化前没有对 $b_i$ 直接作无条件期望。对 $f$ 也可先作光滑卷积，保留两个导数界。

沿用[多重线性还原 (3)](hinge.md#共同角速度的指数矩)。给定好表 $x$ 后，权 $w_i$ 是带符号的 $q f_i x_i/(x_i+\eta)$，允许再乘固定因子，$q=R^{c_1}$，$c_1$ 足够小。按独立集分色和 Hölder，只须对一色 $I$ 估计
$$
      E\!\left[\prod_{i\in I}(1+w_i b_i)\ \middle|\ x,\mathcal O\right].
$$
给定 $I$ 外的第一轴符号，$I$ 内的符号独立，且其均值是
$$
        \tanh\left(\sqrt{x_i}
             \sum_{j\sim i}J'_{ij}\sqrt{x_j}\sigma_j\right),
$$
绝对值至多 $C\sqrt{x_i}$。因此上述乘积只需对圆周上的
$\prod_{i\in I}(1+v_i\cos\theta_i)$ 求平均，$|v_i|\le C|w_i|$。每个因子非负，以指数上估后直接用[加权角平均](field.md#加权角平均)，因为 $\sum |v_i|\le Cq/\delta$，而 $\max|v_i|\le Cq/R$。此步在给定其余符号后仍成立。

由此与[共同角速度的指数矩](hinge.md#共同角速度的指数矩)完全相同，在坏表上用 $|\bar b_i|\le C$，在好表上用上述消去及多重线性还原时的 $C\sum w_i^2$，得到正则化后 $F$ 的角导数在 $\pm q$ 的对数矩母函数至多 $\epsilon q/100$。取首式常数 $C$ 充分大即可。沿整段共同角转动用 Jensen，再补两端的 $f-F$，得到 (1) 的正则化版本。最后在两个端点去掉正则化，因各自没有零坐标原子，取稍小的门槛后即可传递。这一步没有沿未正则化的轨道穿过单轴的零点作分部。

## 再固定第三轴

若 $f$ 单调，另给出 $W$ 中第三轴的全列后，第一轴平方长度与第二轴之和逐点固定，二者按两份 Ising 配分有格条件。两个读数的反向事件有正关联。于是 (1) 经[反向阈值](hinge.md#反向事件同时发生)给出相对再给第三轴后的条件中位数的指数集中，概率在给定 $\mathcal O$ 后对第三轴平均。该测试可读 $\mathcal O$，仍不额外允许它读这根第三轴。仅由这一结论没有消去条件中位数对第三轴的依赖。
