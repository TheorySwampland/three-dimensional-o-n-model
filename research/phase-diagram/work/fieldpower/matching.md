# 在共同背景中匹配两条有大重叠的场腿路径

研究推导，待复核。三维最近邻齐次偶周期图，体积 $V$，$N\ge2$，逆温度在正紧区间，正场 $hX$，$0<h\le1$。写 $M=\langle X_0\rangle$。以下用一份**实配对图**上的插入权，保留给定背景后单次插入与双次插入的确切差别。两张独立图合并后的真空比不需要逐路径估计。

## 配对路径与插入

把普通键及场腿均按指数展开，每处实际半边配对，见[球面配对](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。给每个闭圈权 $N$，两条场腿间的开路权一，按原配分归一。记 $n_i$ 为每点的配对数。将每一条场到场的路按独立公平硬币定向，即使投影出的步列在反向下相同也如此。开路总数 $K$ 是场腿数的一半，故
$$
    \mathbb E K=\frac{V h M}{2},\qquad
    \Delta:=\mathbb E K-\operatorname{Var} K
                  =\frac{Vh}4(M-hM').                              \tag{1}
$$
用 $\gamma$ 表示任意有向普通步列，记 $v_i(\gamma)$ 为访问数，首尾都计入，零步路只计一次。定义
$$
 \begin{aligned}
 b_\gamma(n)
   &=\frac{h^2}{2}\prod_{e\in\gamma}J_e
           \prod_i\prod_{k=0}^{v_i(\gamma)-1}(N+2n_i+2k)^{-1},\\
 b_{\gamma,\eta}(n)
   &=b_\gamma(n)b_\eta(n+v(\gamma)),\qquad
 R_{\gamma,\eta}(n)=\frac{b_{\gamma,\eta}(n)}
                           {b_\gamma(n)b_\eta(n)} .
 \end{aligned}                                                       \tag{2}
$$
只取正强度边。两个末项都对称，$0<R\le1$，不交时 $R=1$。确实，令 $a_i=N/2+n_i$，则
$$
       R_{\gamma,\eta}
         =\prod_i\frac{(a_i)_{v_i(\gamma)}(a_i)_{v_i(\eta)}}
                         {(a_i)_{v_i(\gamma)+v_i(\eta)}} ,
$$
用上升阶乘。下文在相同的 $n$ 上读 $b_\gamma,b_\eta$。双插入用 $b_{\gamma,\eta}$，不能用 $b_\gamma b_\eta$ 代替。

对任意非负测试 $L$，从开路中选一条并从表中扣除它，有
$$
   \mathbb E\sum_{\text{实际开路 }\gamma}
                  L(\gamma,n-v(\gamma))
        =\mathbb E\sum_\gamma b_\gamma(n)L(\gamma,n).               \tag{3}
$$
右边对全部步列求和。两条不同的实际开路按顺序选出并扣除时，同式右边用 $b_{\gamma,\eta}$。逐条插入时，将新增的普通边和场腿副本按行进顺序指派，编号选择消去指数展开中相应的阶乘比，每次经过只增加一个球面配对分母。指定起始场腿的未定向路有两种定向，故一次插入付 $1/2$。这是[场腿路径](bridge.md#路径和长度)在积分掉新增的球面坐标前，改用实际背景配对数的写法。有限图中 $b_\gamma(n)\le b_\gamma(0)$，按步数求和有阶乘尾，故以下平方可积。

## 可先按局部资料筛选

令 $D$ 为确定的位移集合，含零。每条路有一份记录
$$
       \omega_\gamma(n)=\big(\gamma,\ n|_{V(\gamma)+D}\big),
$$
其中 $V(\gamma)$ 是访问点集。令 $p$ 为 (3) 右边在记录上的测度，$p(1)=VhM/2$。对 $L\ge0$ 定义对称正测度
$$
   Q_L(U,W)=\mathbb E\sum_{\gamma,\eta}
                 b_\gamma b_\eta\,\mathbf1_{\{-\log R_{\gamma,\eta}>L\}}
                 \mathbf1_{\{\omega_\gamma\in U,\ \omega_\eta\in W\}} .
$$
于是任意记录集合 $U$ 都满足
$$
   \boxed{\qquad
     \Delta\le p(U^c)+Q_L(U,U)+C V M^4(e^L+|D|).
          \qquad}                                                  \tag{4}
$$
重要的是第一项只按真实路径扣费。共同背景下两条候选路的乘积质量可能很大，单由它的下界不能排除只来自某些罕见的单路。

### 插入和移走的差

任取 $0\le\phi_\gamma(n)\le1$，只依赖 $\omega_\gamma(n)$。记
$$
    B=\sum_\gamma b_\gamma\phi_\gamma,\qquad
    A=\sum_{\text{实际开路 }\gamma}
                    \phi_\gamma(n-v(\gamma)),\qquad
    \nabla_\eta\phi_\gamma
                   =\phi_\gamma(n+v(\eta))-\phi_\gamma(n).
$$
由 (3)，$\mathbb E(A-B)=0$，$\operatorname{Cov}(K,A-B)=\mathbb E B$。展开平方，得
$$
 \begin{aligned}
 \mathbb E(A-B)^2
      ={}& \mathbb E\sum_\gamma b_\gamma\phi_\gamma^2\\
        &+\mathbb E\sum_{\gamma,\eta} b_\gamma b_\eta
                       (1-R_{\gamma,\eta})\phi_\gamma\phi_\eta\\
        &+\mathbb E\sum_{\gamma,\eta} b_{\gamma,\eta}
                        \nabla_\eta\phi_\gamma\,\nabla_\gamma\phi_\eta .
 \end{aligned}                                                       \tag{5}
$$
确实 $A^2$ 的异路项用双插入后，是两处 $\phi$ 各在已经加回另一条路的表上读。$AB$ 的一处在原表上读，另一处在加回第一条路后读。补出差的乘积后，$B^2$ 余下的权正是 $b_\gamma b_\eta-b_{\gamma,\eta}$。由 $\operatorname{Var}(K-A+B)\ge0$，用 (5) 右边第一行换成 $\mathbb E\sum b_\gamma(1-\phi_\gamma)^2$，就给出了 $\Delta$ 的上界。

### 真图上的两个标记

任意两点 $i,j$，包括同点，都有
$$
    \mathbb E\sum_\gamma b_\gamma v_i(\gamma)\le C M^2,\qquad
    \mathbb E\sum_{\gamma,\eta} b_{\gamma,\eta}
                          v_i(\gamma)v_j(\eta)\le C M^4 .          \tag{6}
$$
把 (3) 还原为真实图。在所选的每一条路上，按标记访问切开一个配对，将旧的两个端分别接到两枚指定的外腿 $z=X+\mathrm iY$。其余不动。新外腿都走到场，因为标记在不同的开路上。反过来，分别合并指定的外腿对，就能恢复两条有向路和标记。要求外腿的去向不会产生负项，因同号腿互接权为零。切口处多一个配对，旧权至多要补一个普通度数的一次因子。同点双标记时至多是二次。用[有限荷度数界](../disorder/charge.md#有限荷下的局部度数)吸收，再用[同号上界](../anisotropy/harmonic.md#改变场强的两个界)，分别给 $C\langle z_i^2\rangle\le C M^2$ 和 $C\langle z_i^2 z_j^2\rangle\le C M^4$。多点同号上界由对同号源逐次用 Rayleigh 比较得到。

取 $\phi_\gamma=\mathbf1_{\{\omega_\gamma\in U\}}$。在 (5) 末行，$\nabla_\eta\phi_\gamma\ne0$ 要求 $\eta$ 到过 $V(\gamma)+D$，所以用 (6) 至多付 $CV |D| M^4$。中间一行里 $-\log R\le L$ 的部分要求两路相交，且 $b_\gamma b_\eta\le e^L b_{\gamma,\eta}$，故至多付 $CV e^L M^4$。余项由 $Q_L(U,U)$ 控制。这证明 (4)。

## 两个边缘都由真路径控制

设 $\delta=\Delta-C V M^4(e^L+|D|)>0$，常数用 (4) 中的同一个。则存在记录对上的对称测度 $\Gamma$，满足
$$
    \boxed{\qquad
      \Gamma(1)\ge\delta,\qquad
      0\le\Gamma\le Q_L,\qquad
      \Gamma(\cdot,\Omega)\le p,\quad\Gamma(\Omega,\cdot)\le p .
       \qquad}                                                       \tag{7}
$$
这里 $\Omega$ 为记录空间。确实，取左右两份记录，从源点连左侧、从右侧连汇点，都以 $p$ 为容量。左右之间用 $Q_L$ 为容量。任一割的容量为
$$
        p(S^c)+p(T^c)+Q_L(S,T)
             \ \ge\ p((S\cap T)^c)+Q_L(S\cap T,S\cap T)
             \ \ge\ \delta ,
$$
其中 $S$ 是留在源侧的左点，$T$ 是留在汇侧的右点。记录空间可数。先限制到递增有限集，损失至多两份 $p$ 的尾，用有限最大流最小割定理。输出的边缘受同一有限测度控制，故可取紧的逐项子列。极限对称化即得。

特别，取[同阶序列](bridge.md#按实际导数选择访问)，$N\ge3$，$M=u^5,\ h\asymp u^{11}$，且 $M-hM'\gtrsim M$。可任取
$$
      L=\lambda\log(1/u),\qquad 0<\lambda<4,\qquad |D|=o(u^{-4}).
$$
此时 $\delta\gtrsim VhM$。按 (7) 归一后的两份记录中，背景在记录的全部交叠位置一致，单份记录的概率受真实路径记录概率的固定倍控制。两路间的 $-\log R$ 至少为 $L$，由两份记录可以计算。并且交叠的**不同访问点数**趋于无穷，按上述归一测度依概率成立。

最后一条用 $a_i\ge1$ 给
$$
          -\log R\le
            (\log 2)\sum_{i\in V(\gamma)\cap V(\eta)}
                                     (v_i(\gamma)+v_i(\eta)).
$$
在真实路径律下 $\max_i v_i=o(\log(1/u))$ 依概率成立。事实上 (6) 第一式的证明也可在左边多乘 $e^{A v_i}$，右边付 $C_A$，任意固定 $A$ 均可。因为访问数不超过切口的普通端数加一，固定余荷下度数指数矩有界。对 $i$ 求和并除以 $p(1)$，给 $\Pr(\max_i v_i>m)\le C_A(M/h)e^{-Am}$。取 $m=\varepsilon\log(1/u)$ 再选 $A>6/\varepsilon$ 即得。由 (7) 可同时对两路使用该界。

即使如此也没有证明这类匹配不存在。两路的边缘可以分别典型，但在 $\Gamma$ 下并不独立。尤其不能在 $\Gamma$ 下把同点访问概率直接相乘。
