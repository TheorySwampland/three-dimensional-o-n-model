# 四元数副本与高斯角速度

单位四元数的左右乘法给出四分量球面模型的一种条件独立表示。端场方向相同的时候，单份配分函数的端角导数有确定的小速度表示。其代价只含两点的磁化乘积。这里分别给出高斯空间的负一阶估计与零阶目标，两者间还有差距。

## 双份提升

有限图上取单位四元数 $s_i=T_i+\mathbf i Y_i+\mathbf j Z_i+\mathbf k W_i$，参考律为独立 Haar 概率，权重
$$
  \exp\left(\sum_{e=ij}J_e\,s_i\cdot s_j+
                          \sum_i H_i T_i\right),
  \qquad J_e,H_i\ge0 .
$$
内积为 $x\cdot y=\operatorname{Re}(\bar x y)$。边任选方向，只计一次。令 $\rho$ 为每条边一个标准四维高斯 $\omega_e$，每个有场点一个标准四维高斯 $\zeta_i$ 的独立联合律。令 $G=(\omega,\zeta)$，
$$
 B_{ij}(g)=\bar g_i g_j,\qquad
 Z(G)=\int\exp\left(\sum_{e=ij}\sqrt{J_e}\,\omega_e\cdot B_{ij}(g)
                      +\sum_i\sqrt{H_i}\,\zeta_i\cdot g_i\right)\,dg ,
$$
$dg$ 为各点单位四元数的独立 Haar 概率。取
$$
        d\mu=\frac{Z(G)^2\,d\rho(G)}{\int Z^2\,d\rho},
$$
给定 $G$ 后按单份 $Z(G)$ 的律独立抽 $g,h$，以方括号 $[\ ]_G$ 表示该条件期望。则
$$
                   s_i=g_i\bar h_i
$$
恰有上述球面律。事实上两份乘积中的高斯积分除常数外，每边给出
$$
 \exp\left(J_{ij} B_{ij}(g)\cdot B_{ij}(h)\right)
    =\exp\left(J_{ij}\operatorname{Re}(\bar s_j s_i)\right).
$$
每点同样给出 $e^{H_i T_i}$，再对 $g$ 逐点作 Haar 变量替换即可。加权常数为 $\int Z^2d\rho=e^{\sum_e J_e+\sum_i H_i}$ 乘原球面配分函数。

## 伴随矩与插入一条边

固定 $a=\mathbf i$，令
$$
        A_{ij}(g)=\bar g_i a g_j,\qquad
        q_i(g)=A_{ii}(g)=\bar g_i a g_i .
$$
$q_i$ 为纯虚单位四元数。对任意 $i,j$，包括 $i=j$，有精确公式
$$
 \boxed{\quad
   \mathbb E_\mu|[A_{ij}]_G|^2
       =\langle T_iT_j-Y_iY_j\rangle
       \le m_i m_j,\qquad m_i=\langle T_i\rangle .
 \quad}                                                              \tag{1}
$$
左边因副本条件独立等于
$$
 \mathbb E\operatorname{Re}(\bar g_j\bar a g_i\bar h_i a h_j)
    =\mathbb E\operatorname{Re}(\bar s_j\bar a s_i a)
    =\langle T_iT_j+Y_iY_j-Z_iZ_j-W_iW_j\rangle .
$$
三个无场分量等价，得到等式。上界用[余维二协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)
$\operatorname{Cov}(T_i,T_j)\le\langle Y_iY_j\rangle$。特别地
$$
                  \mathbb E_\mu|[q_i]_G|^2\le m_i^2 .
$$
与此相对，$\mathbb E_\mu|[B_{ij}]_G|^2=\langle s_i\cdot s_j\rangle$，没有相同的小量。$A_{ij}=q_i B_{ij}=B_{ij}q_j$ 在单份样本上逐点成立，取条件期望后通常不能把右侧两个因子分开。

## 端角与高斯散度

令 $H=L+R$，两者非负且支撑不交。记 $K_{ij}=\langle Y_iY_j\rangle$，$\Gamma=L^{\mathsf T} K R$。用 $D$ 表示只在 $R$ 支撑上将 $\zeta_i$ 变为 $e^{-t a}\zeta_i$ 的零时导数，即等价于在单份配分的对应场因子内把 $g_i$ 变为 $e^{t a}g_i$。令 $s=D\log Z$，这里无下标的 $s$ 为实函数。则
$$
                \boxed{\quad \mathbb E_\mu s^2=\Gamma .\quad}         \tag{2}
$$
确实 $D$ 对 $\rho$ 反对称，$\int(DZ)^2d\rho=-\int ZD^2 Z\,d\rho$。将转角只加于第一副本再作高斯积分，原球面模型上右端实场项变为 $R_i(T_i\cos t-Y_i\sin t)$。故右侧除以 $\int Z^2d\rho$ 得 $\sum R_i m_i-R^{\mathsf T} K R$。整体转动给出 $m=K(L+R)$，即得 (2)。

任取实数 $f_i$，在 $L$ 上为零、在 $R$ 上为一。记 $d_e=f_i-f_j$，定义只有边分量的向量场
$$
                  V_e=\sqrt{J_e}\,d_e[A_{ij}]_G .
$$
在单份积分中作 $g_i\mapsto e^{t f_i a}g_i$。边的导数为 $-d_e A_{ij}$，故
$$
      s=\sum_e\omega_e\cdot V_e,\qquad
      \operatorname{div}_{\omega_e}(Z V_e)=0,\qquad
      DZ=\nabla_\rho^*(ZV) .                                         \tag{3}
$$
第二式来自 $A_{ij}\cdot B_{ij}=0$，$\nabla_\rho^*v=\sum_e(\omega_e\cdot v_e-\operatorname{div}_{\omega_e}v_e)$。由 (1)，
$$
            \mathbb E_\mu |V|^2\le\sum_e J_e d_e^2 m_i m_j .           \tag{4}
$$
因此对任意光滑测试函数 $\Phi$，
$$
  \left|\int (DZ)\Phi\,d\rho\right|^2
     \le \left(\int Z^2 d\rho\right)
        \left(\sum_e J_e d_e^2 m_i m_j\right)
             \int\!\sum_{e:d_e\ne0}|\nabla_{\omega_e}\Phi|^2\,d\rho . \tag{5}
$$
所有运算可先对紧支撑测试作，有限图上 $Z$ 和任意固定阶导数至多按 $e^{C(1+|G|)}$ 增长，故可去掉截断。

## 右乘形式

还可用三个虚单位 $a_1,a_2,a_3$ 作标准正交基。令 $\mathscr L_{e,b}$ 将 $\omega_e$ 变为 $e^{t a_b}\omega_e$，$\mathscr R_{e,b}$ 将其变为 $\omega_e e^{t a_b}$，均取零时导数。因纯虚单位的左右乘均为反对称实矩阵，(3) 也可写为
$$
 DZ=-\sum_{e=ij,b} d_e\,\mathscr L_{e,b}\big(Z[q_i\cdot a_b]_G\big)
    =-\sum_{e=ij,b} d_e\,\mathscr R_{e,b}\big(Z[q_j\cdot a_b]_G\big).
                                                                         \tag{6}
$$
这是对 (1) 中单点伴随矩的直接应用。导数作用在未归一的整个矩上。把 $\mathscr L$ 或 $\mathscr R$ 移到测试时没有高斯散度项，因为两者保持高斯测度不变。

## 四维子空间

在[自由柱](../hodge.md)上可把两端方向都取为同一 $cX+bT$，$c,b>0$ 且 $c^2+b^2=1$，中间场只沿 $X$。此时 $N\ge5$ 即可。固定除 $T,Y,Z,W$ 外的全部坐标，记剩余半径 $\lambda_i$，在其余四维归一化后使用上式，边强变为 $J_{ij}\lambda_i\lambda_j$，两组场变为 $b\lambda_i L_i,b\lambda_i R_i$。逐环境的 $\Gamma$ 取平均恰为原来的 $b^2 L^{\mathsf T} K R$。设 $p_i=\lambda_i m_i$，则 (4) 的平均上界是
$$
 \sum_{e=ij}J_e d_e^2\,\mathbb E[p_i p_j]
       \le \sum_e J_e d_e^2\min(\langle T_i\rangle,\langle T_j\rangle).
$$
因 $0\le p_i\le1$，而原律下 $\langle T_i\rangle=b(K(L+R))_i$。对中段线性剖面，这个上界只付中段一阶响应总和乘 $O(n^{-2})$。不过 (5) 给的是负一阶估计，(2) 需要零阶范数。直接取 $\Phi=DZ$ 还会引入边高斯梯度的能量。

其实平均时保留 (1) 的等式到最后，再对全模型使用同一余维二协方差支配，可取更好的上界。记 $z=K(L+R)$，这里 $K$ 是原模型的横向核。额外条件数据的平均记 $\mathbb E_{\rm ext}$，则
$$
 \begin{aligned}
 \mathbb E_{\rm ext}\mathbb E_{\mu}|V|^2
 &=\sum_{e=ij}J_e d_e^2\,\langle T_iT_j-Y_iY_j\rangle\\
 &\le b^2\sum_{e=ij}J_e d_e^2 z_i z_j .
 \end{aligned}                                                       \tag{7}
$$
条件半径正好把四维归一化分量还原为原自旋的真实分量。第二行中只有 $X,T$ 两根受场轴，故可直接使用原模型的支配。

## 单点四元数矩的一阶关系

回到单位四元数模型。写 $e_0=1,e_1=\mathbf i,e_2=\mathbf j,e_3=\mathbf k$。对四元数值函数定义右乘的两个 Dirac 算子
$$
 \mathscr D_e P=\sum_{\alpha=0}^3 (\partial_{\omega_{e,\alpha}}P)e_\alpha,
 \qquad
 \overline{\mathscr D}_e P
     =\sum_{\alpha=0}^3(\partial_{\omega_{e,\alpha}}P)\bar e_\alpha.
$$
横线表示把基共轭，两者乘积为四维 Laplace 算子。令
$$
            p_i=Z[g_i]_G,\qquad
            C_{ij}^a=Z[\bar g_i a g_j]_G .
$$
此处 $a$ 也允许任意固定四元数。逐边微分给出
$$
 \begin{array}{ll}
  \mathscr D_e p_i=\sqrt{J_e}p_j,&
  \overline{\mathscr D}_e p_j=\sqrt{J_e}p_i,\\
  \mathscr D_e C_{ki}^a=\sqrt{J_e}C_{kj}^a,&
  \overline{\mathscr D}_e C_{kj}^a=\sqrt{J_e}C_{ki}^a ,
 \end{array}\qquad e=ij.                                              \tag{8}
$$
因为在积分中求导就在右边乘 $\sqrt{J_e}\bar g_i g_j$ 或其共轭。这些方程对 $D p,D C$ 也成立，$D$ 只作用于右端高斯变量。对每个固定的边 $e$，$Z,p_i,C_{ij}^a$ 及右端角导数都满足
$$
                           \Delta_{\omega_e} U=J_e U .                \tag{9}
$$
最后一式也从 $|B_e|=1$ 直接看出。

用 $\langle\!\langle U,V\rangle\!\rangle=\int U\cdot V\,d\rho/\int Z^2d\rho$。单点矩有
$$
 \langle\!\langle p_i,p_i\rangle\!\rangle=m_i,\qquad
 \langle\!\langle a p_i,D p_i\rangle\!\rangle=-(KR)_i,
 \qquad a=\mathbf i .                                                 \tag{10}
$$
为见第二式，让 $D$ 作用在 $h$ 副本，$\operatorname{Re}(\overline{a g_i}h_i)=-Y_i$，而物理转角导数为 $+\sum R_j Y_j$。
