# 任意三次磁态在远字母上的标记公式

**研究推导，待复核。** 取三维临界自由 XY 的一份伸缩不动磁聚点 $Q$，单色单位距二点为一，磁维数 $h$。固定[同一真场上的字母](../modulus/label.md#在真磁场上实现固定字母) $W$ 及其平移不动字母律 $q$，格长变换用固定的 $K$、大奇数 $b$。取任意内部 $O(2)$ 及完整立方群不变的三次磁态 $z$，相应实标量初级记作 $A$，允许 $z=0$。用
$$
        D_z f=\sum_{i\in\mathbb Z^3} E_q[f\,\tau_i U_3 z]
$$
表示[整盒配对 (1)](../equator/reverse.md#结论)的方向。以下不需要已有通过 $Q$ 的不动场弧，也不需要一份关于所有场的可微概率表。

## 三次势有一格内的表示

以 $Q_u$ 记最大范数半宽 $u$ 的格胞内盒，取报告支撑 $Q_{u_0}\Subset Q_u\Subset Q_{1/2}$。取 $\epsilon>0$ 充分小，在 $Q_{u_0}$ 的 $2\epsilon$ 邻域上 $\chi=1$，$\chi$ 连同 $2\epsilon$ 增厚都在 $Q_u$ 内，保持立方对称。用[球面真代表](../oddgain/fixed.md#有限带在真球上的矩) $A_\epsilon(y)$。记
$$
   \Theta=\int_{[-1/2,1/2)^3} A_\epsilon(y)\,d^3y,\qquad
        Z=\int \chi(y)(A_{\epsilon/b}(y)-A_\epsilon(y))\,d^3y.
$$
$Z$ 与本格胞 $Q_u$ 外一切二阶真测量的配对为零。取常概率向量 $p_c$ 保持所选有限群对称。令
$$
       V^0_c=(W_c-p_c)Z,\qquad
       V=\sum_{j=0}^\infty G^j V^0 .
$$
$G$ 是[在 $W$ 处逐子格换一次有号核](../modulus/label.md#在真磁场上实现固定字母)的算子。对称零和核的二阶范数有严格收缩，更新时所有用到的子核支撑仍在 $Q_u$ 内。因此 $V$ 有二阶上盖 $C_Q\|z\|$，且逐样本和为零。记 $\mathcal R$ 为给出所有字母后对物理变量取条件期望，$I(V)$ 为给出所有字母后对 $V_{Y_0}/W_{Y_0}$ 取条件期望。则
$$
            \boxed{\qquad U_3 z=\mathcal R\Theta+I(V).\qquad}      \tag{1}
$$

确实 $\mathcal P\mathcal R\Theta$ 在[单步公式 (3)](../modulus/packet.md#真实字母和局部物理变量的两种传播)中将 $\epsilon$ 换成 $\epsilon/b$，因为 $A$ 的三次权与体积抵消。两者之差在 $\chi$ 外对全部字母配对为零，$\chi$ 内的配对恰是 $I(V^0)$。这里 $p_c$ 替代 $W_c$ 的一项对任一柱都为零，因其余报告在 $Q_u$ 外。用 $\mathcal P I(V')=I(GV')$ 逐次迭代即得
$$
             \mathcal P^k\mathcal R\Theta
                   \ \longrightarrow\ \mathcal R\Theta+I(V)
                               \qquad\text{于 }L^2(q).
$$
另一方面 $\mathcal R\Theta$ 是[有指数层尾且 $J_{\le3}$ 恰为 $z$ 的势](fisher.md#投影到字母)，故[整格谱 (1)](../modulus/packet.md#结论)给同一极限 $U_3 z$。这证明 (1)。此构造不从一条参数曲线对固定点求导。

## 各处使用不同的重块层数

取有界标记 $m^a(c)$，$a=1,2$，按内部实向量变换，空间立方不变。设
$$
           M^a=\sum_c m^a(c)W_c,\qquad
           V_m^a=\sum_c m^a(c)V_c .
$$
按[首磁系数](../relative/step.md#磁腿与长块平均)，$M^a$ 在自己的单位下最低磁投影为 $l\phi^a(0)$，$l>0$，$\phi^a$ 是第 $a$ 色磁点。可固定标记的共同正向。若从原字母经 $j$ 步生成一枚较粗字母，记该处标记给定原字母的均值为 $m_j^a$，在原字母格上支于边长 $b^j$ 的母格胞。以奇格中心整格平移，$j$ 可各处不同，只要求所用母格胞互离。

取 $f=\prod_i m_{j_i}^{a_i}$，将所有坐标再缩放 $1/N$，令 $x_i$ 为母胞中心，$t_i=b^{j_i}/N$。以 $M_i$、$V_{m,i}$ 表将本色核放在该中心、缩放到格长 $t_i$。在不动磁场上有
$$
 \begin{aligned}
    E_q f&=E_Q\prod_i M_i,\\
    D_z f&=\sum_i E_Q\left[N_i\prod_{k\ne i}M_k\right]
        +\int_{\min_i |y-x_i|/(2t_i)>1}
                         E_Q\left[A(y)\prod_i M_i\right]\,d^3 y ,\\
     N_i&=V_{m,i}
         +M_i\int_{|y-x_i|\le2t_i} A_{\epsilon t_i}(y)\,d^3y .
 \end{aligned}                                                      \tag{2}
$$
最后两行只用于半径 $10t_i$ 的各球互离时。上式 $N_i$ 是真场读数，$N$ 只作格长的统一换算。

第一行由局部固定核和各母胞输入的私有数独立即得。对第二行，先只读原字母。用 (1) 后，在不读的字母处，给场再平均使私有数一项为零。$\Theta$ 在其余位置合成体积分。靠近一枚标记时保留 $A_\epsilon$，其余位置可以撤回点，故有 (2)。无穷远绝对可积见[外侧点的反演上盖 (4)](fisher.md#投影到字母)。

现在将单个母胞的全部子胞合并一层。原私有数项在给定场后合成 $GV$。在这枚母胞单位下，此处的体积分由 $A_{\epsilon/b}$ 换成 $A_\epsilon$，差项对外读数只在 $\chi$ 内留下，恰给 $V^0$。故合成的核正是 $GV+V^0=V$。活动子胞都落在母胞 $Q_u$ 内，非活动子胞的补入积分可先在报告支撑以外换任一足够小的球面代表。与相邻母胞贴边处，积分球只须避开实际信号的严格内支撑。更具体地，每次合并只用母胞本身的体积分，$V^0$ 的等式先对母字母的概率核检验，外面只乘其它标记的概率核，未乘另一处插入。迭代到各自指定的层即得 (2)。该推导在每次合并时只处理一枚标量插入，所以允许所有 $j_i$ 不同。

## 远字母首项的三个系数

令 $G_Q(x)=E_Q\prod_{i=1}^n\phi^{a_i}(x_i)$，$x_i$ 在一固定有界盒，$\omega=\min(1,\min_{i\ne j}|x_i-x_j|)>0$，$t=\max_i t_i$。令
$$
        \lambda_z=\langle\phi^1(0)A(e_1)\phi^1(\infty)\rangle_Q,
                 \qquad h'_z=-4\pi\lambda_z .
$$
存在实线性函数 $c_z$，只依赖 $Q$、标记与固定通道，使在任意固定 $n$、固定 $\max_i t_i/\min_i t_i$ 上有
$$
 \boxed{\begin{aligned}
  \frac{D_z f}{l^n\prod_i t_i^h}
        &=\mathcal V_Q(z)G_Q(x)
              +\left(n c_z+h'_z\sum_i\log t_i\right)G_Q(x)\\
        &\hspace{9mm}+O\big(\|z\|\,t^\eta\omega^{-C_n}\big).
 \end{aligned}}                                                      \tag{3}
$$
这里 $\eta>0$ 可固定，$t\le c_n\omega$。上盖常数可依赖格长比，$\eta,C_n$ 不需依赖它。$\mathcal V$ 用[点磁矩的真实响应](insertion.md#单位和局部减项)。特别在间距一的两个同色点上 $\mathcal V G=0$，因此 $c_z$ 是每条标记腿的共同常数。

### 一枚标记附近

只看一处，先用它自己的单位。$M^a$ 在半径一球面投影后有有界代表，$\phi^a(0)$ 也有[全正预测的有界代表](../aperture/principal.md#两种真实预测)。把二者相减，
$$
                 M^a=l\phi^a(0)+B^a .
$$
这个式子在半径一球面使用，$B^a$ 的能量至少 $h+\delta$，$\delta>0$ 由[最低层隙](../screening/low.md)取得。对半径 $s\ge1$ 的球面预测，在任意固定有限 $p$ 阶中
$$
     \|\Pi_s B^a\|_p\le C_{Q,p}s^{-h-\delta},\qquad
     \|\Pi_s M^a\|_p\le C_{Q,p}s^{-h}.                              \tag{4}
$$
固定 $Q$ 即可。对有限能量至 $K$ 的部分按[有限带任意矩](../oddgain/fixed.md#有限带在真球上的矩)。余项的二阶费用至多 $C s^{-K}$，任一固定高阶有界，因为完整预测为收缩且有限带有该矩。取 $K$ 足够大再插值即得 (4)。同样，对只有二阶上界的局部读数，只在二阶用其能量下界。

取 $s=2,4,8,\ldots$，令
$$
     B_s^a=\int_{s<|y|\le2s}
                  A_{s/16}(y)\,(\Pi_{s/2}B^a)\,d^3y .
$$
可先在外部配对下作这次替换。半径 $3s$ 内的这份读数在二阶至多 $C_Q\|z\|s^{-h-\delta}$，用 (4) 的四阶及 $A$ 的四阶。球面最低投影是单色磁腿系数 $\beta_s\phi^a(0)$，其中 $|\beta_s|\le C_Q\|z\|s^{-\delta}$，因为在半径 $3s$ 上磁腿自身的范数为 $(3s)^{-h}$。两色的系数相同，按内部带号置换即可。积分上界 $2s$ 改为任一中间半径，估计保持。将 (2) 中的一格 $N_i$ 换回单位格，作为一枚支于半径三内的二阶真读数，最低投影系数记为 $\beta_0$，有 $|\beta_0|\le C_Q\|z\|$。

写 $L$ 为本腿单位中到其它腿最小距离的一个充分小固定比例。将 $\beta_0$ 和所有 $B_s^a$ 到 $s\le L/8$ 的小环读数继续投到 $L$ 球面。减去各自最低投影后总二阶至多
$$
      C_Q\|z\| L^{-h-\delta}\log(2+L).
$$
首端或末端只取部分环同样成立。系数和可以补到无穷远，损失至多 $C_Q\|z\|L^{-\delta}$。因此在印回物理坐标时，这一腿的 $N_i$ 和半径 $2t_i$ 以外至本腿小邻域中的 $B$ 部分，合成一枚
$$
            t_i^h\left(\beta_0+\sum_{s=2,4,\ldots}\beta_s\right)
                        \phi^{a_i}(x_i)
$$
并只留上述二阶余项。其余各腿分别在本身半径 $c\omega$ 的球面上预测，用 (4) 在任意固定阶取得 $C(t_i/\omega)^h$，因此可相乘后配此二阶余项。若改用所示主项，余下各腿换成 $l t_i^h\phi^{a_i}$ 的误差再用 (4)。这里可对每一处分别取小邻域为半径 $\omega/100$。直径有界时各项仅额外损 $\omega$ 的固定负幂。

### 余下的积分

在每处小邻域中尚有 $l t_i^h\phi^{a_i}$ 与 $A(y)$ 的积分。先预测其它腿。按[磁腿局部减项](fisher.md#球孔插入可按格胞分配)，在 $r=|y-x_i|<\omega/100$ 时，$r^3 A(y)\phi^{a_i}(x_i)$ 扣去 $\lambda_z\phi^{a_i}(x_i)$ 后，在半径 $\omega/10$ 的球面二阶费用至多 $C\|z\|\omega^{-h}(r/\omega)^\delta$，必要时从开始缩小 $\delta$。所以把其它腿换成主项的误差至多
$$
      C\|z\|\omega^{-C_n}
          \Big(\prod_i t_i^h\Big)t^\delta\log(2/t).
$$
在离全部腿 $\omega/100$ 以上的区域，先对所有标记用 (4)，$A$ 用余量内的真代表，远处用[球反演](fisher.md#投影到字母)给 $C(1+|y|)^{-6}$，上式仍有效。

于是余下的主积分正是对普通磁点在半径 $2t_i$ 处截孔。由[参考二点常数为零](curvature.md#参考二点的有限常数)，它等于
$$
    \mathcal V_Q(z)G_Q+
                 h'_z \sum_i\log(2t_i)\,G_Q
                        +O(\|z\|\omega^{-C_n}t^\delta).
$$
由此得到 (3)，可取 $\eta=\delta/2$，且
$$
               c_z=l^{-1}\left(\beta_0+
                            \sum_{s=2,4,\ldots}\beta_s\right)
                                + h'_z\log 2 .
$$
该式给出的数与所用 $\epsilon,\chi$ 无关，由两点的 (3) 直接看出。三次势的任意方向都已处理，不要求 $z$ 先被识别为弧切向。
