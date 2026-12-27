# 每处二荷取一份随机方向

**研究推导，待复核。** 这是[带内多真点上界](../frame/multi.md#结论)在三分量将用到的有限图步骤。原有的普通背景先改成一根实轴。每处二荷的两根同号真腿取同一个随机零方向，整张表只需平均到二次项。因而至多在两处处理重复腿，其余实腿只占据一根轴。

## 有限图

任意有限零场铁磁球面图，$N\ge3$。用三根实坐标 $X,Y,Z$，不乘额外常数。$z=X+\mathrm iY$。对非负窗 $a$ 写 $X_a=\sum_i a_i X_i$ 等，窗可以是真点。置
$$
      U_\theta=X+\mathrm i(\cos\theta\,Y+\sin\theta\, Z).
$$
无共轭的配对内积中 $X$ 与 $X$ 或 $U_\theta$ 的内积为一，$U_\theta$ 与 $U_\psi$ 为 $1-\cos(\theta-\psi)$。故这类乘积的配对项全非负。

给 $r$ 处二荷，真腿窗 $a_i$，固定伙伴 $b_i$，额外尺度 $c_i>0$。另有 $m$ 根普通腿，窗为 $d_j$。取独立均匀角 $\theta_i$。写
$$
 \begin{gathered}
     B_\theta=\prod_{i=1}^r U_{\theta_i}(a_i)\,X_{b_i},
       \qquad B_0^{\rm r}=\prod_{i=1}^r X_{a_i}X_{b_i},\qquad
         M=\langle B_0^{\rm r}\rangle>0,\\
     (W_1,\ldots,W_{r+m})
             =\left((U_{\theta_i}(a_i)/c_i)_{i\le r},
                                        (X_{d_j})_{j\le m}\right),\\
     P_\theta(t)=
             \left\langle B_\theta\prod_j(1+t W_j)\right\rangle .
 \end{gathered}
$$
在从 $B_\theta$ 和全部 $W_j$ 组成的表中，把每条腿换为对应窗的 $z$ 或 $\bar z$，保留 $1/c_i$ 因子，要求同一 $i$ 的两枚 $a_i$ 同号。记所获磁矩为 $C_*$。则
$$
    \boxed{\qquad
         C_*\ \le\ M\exp\left\{ C(r+m)
               +C\,\mathbb E_\theta\big[[t^2]P_\theta(t)\big]/M\right\}.
                   \qquad}                                         \tag{1}
$$
这里 $C$ 为绝对常数。特别地，不需对给定的每一份角度取得带背景的均匀上界。

### 对数上界

取[实锥](../blocktilt/boost.md#实锥)的时间轴 $X$，故 $-\mathrm i U_\theta$ 和 $-\mathrm i X$ 都是允许的方向。将背景直接偏导固定，每根 $W_j$ 只取一次，使 $P_\theta(-\mathrm i t)$ 为实根式或零。由零场反号和配对非负，$P_\theta$ 是偶式，系数非负。在 $P_\theta(0)>0$ 时有
$$
       P_\theta(t)/P_\theta(0)=\prod_\nu(1+t^2\lambda_\nu),
                \qquad\lambda_\nu>0 .
$$
因而
$$
       \log P_\theta(1)\le \log P_\theta(0)
                            +[t^2]P_\theta(t)/P_\theta(0).
$$
角平均给 $\mathbb E_\theta P_\theta(0)=M$。又 $P_\theta(0)\le 2^r M$，按配对逐项比较即可。以 $P_\theta(0)/M$ 倾斜角平均，记为 $\mathbb E_\star$，得
$$
       \mathbb E_\star\log P_\theta(1)
          \le \log M+r\log 2+\mathbb E_\theta\big[[t^2]P_\theta(t)\big]/M.
                                                                    \tag{2}
$$

### 同号腿的代价

在倾斜律中，固定其余角度时任一 $\theta_i$ 的条件密度相对均匀律至多为二。因为在 $P_\theta(0)$ 中该腿只有一份，逐配对只出现常数或一个 $1-\cos(\theta_i-\theta_j)$，两者的平均均为一。特别对不同 $i,j$，
$$
                 \mathbb E_\star\log(1-\cos(\theta_i-\theta_j))\ge-C
$$
由对数奇性的可积性即可。

设 $C_*>0$，按其真实配对项质量规范成概率。每项中端腿配对内积都是二。在 $P_\theta(1)$ 保留全部可选腿及同一批配对，角度替换只改变端腿内积，其余路径、普通边和球面因子均相同。两个同一 $i$ 的真腿在这批配对中不会直接相接，因此新内积均为一或上面的不同角因子。按原项概率作对数 Jensen，再取倾斜平均，即有
$$
                 \mathbb E_\star\log P_\theta(1)
                         \ge \log C_*-C(r+m).
$$
与 (2) 合用得 (1)。随机方向仅用于证明，$C_*$ 可预先指定任意合法的正负号。

## 四腿可以全取实轴或零方向

给任一偶数条 $X$ 或 $U_\theta$ 的背景及任意同类的四根新腿 $1,2,3,4$。各腿仍可用非负窗和正系数。背景质量正，$L$ 表插入背景且除以背景质量，$a_{ij}=L(i j),\ b=L(1234)$。则
$$
   \boxed{\qquad
       |\sqrt b-\sqrt{a_{12}a_{34}}|
          \le\sqrt{a_{13}a_{24}}+\sqrt{a_{14}a_{23}} .
          \qquad}                                                   \tag{3}
$$
事实上同一实锥给出实稳定式
$$
       1-\sum_{i<j}a_{ij}t_i t_j+b t_1t_2t_3t_4 .
$$
各 $a_{ij},b$ 非负。在 $t_1=x,t_2=y$ 取实值，对 $t_3,t_4$ 用 Rayleigh，得到
$$
       (a_{13}x+a_{23}y)(a_{14}x+a_{24}y)
                        +(1-a_{12} xy)(a_{34}-b xy)\ge0 .
$$
固定 $xy=w>0$，对正 $x,y$ 取下确界，首项给 $w(\sqrt{a_{13}a_{24}}+\sqrt{a_{14}a_{23}})^2$。除以 $w$ 后再取下确界即证 (3)，包括有零项时的极限。本式在所有标签都已有正负号时退回[荷交换](../../large-charge/labelexchange.md#三角不等式)的情形，此处允许背景中仅保留一两枚零方向，其余全部用实方向。
