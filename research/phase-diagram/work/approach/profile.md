# 有序点附近的真实易面磁化剖面

研究推导，待复核。三维最近邻，$N=3,4$，$P=(X,Y)$，$Q=Z$ 或 $(Z,W)$，$a=|P|^2$。以 $\mathcal M(\gamma,\kappa,u,h)$ 表指数
$$
       \sum_{ij}(\gamma P_i\cdot P_j+\kappa Q_i\cdot Q_j)
                +\sum_i(u a_i+h Z_i)
$$
下，加 $t\sum_i X_i$ 后的体压强在 $t=0$ 的右导数。$u,h,\gamma-\kappa\ge0$，只在 $t=0$ 读未加活动场的磁化。这一页不假定无序发散点减键后的行为。

在各向同性有序点 $\beta$，记 $m=m_*(\beta)>0$，取 $+Z$ 纯态 $\nu$，写
$$
         a_2=\nu(Z_0^2-X_0^2),\qquad
            b_1=\nu(Z_0Z_{e_1}-X_0X_{e_1}).
$$
有 $0<a_2\asymp b_1\le m^2$，在固定正紧温区上常数一致，由[真实路的访问](../relink/speed.md#任意尺度的上界)，亦可沿[同号荷正性](../relink/self.md#各点的一腿及任意阶的平均)及[单腿换位](../fieldpower/outer.md#两次使用同一枚外腿)取极限。

## 任意固定比例的极限

若 $\epsilon\downarrow0$，取 $\beta_\epsilon\to\beta$，
$$
 \gamma=\beta_\epsilon+\epsilon v,\quad
 \kappa=\beta_\epsilon+\epsilon w,\quad
 u=\epsilon l,\qquad h=\epsilon H ,
$$
$v\ge w$，$l,H\ge0$，允许这四个系数随 $\epsilon$ 收敛，下式用极限值。令 $B=3 b_1(v-w)+a_2 l$，要求 $B>0$。则
$$
 \boxed{\quad
        \mathcal M(\gamma,\kappa,u,h)
          \ \longrightarrow\
       m\sqrt{1-\min\{1,m H/(2B)\}^2}.
      \quad}                                                       \tag{1}
$$
任一平移不变 Gibbs 态的被动 $Z$ 均值趋于 $m\min\{1,m H/(2B)\}$。若 $B=0,H>0$，结论按比值为无穷读取。极限在有序紧区间及满足同一非退化条件的紧系数集上一致。

按[同温选态](../../../ising-to-o-n/work/continuity/sphere.md#定理)，所有平移不变极限均为 $\beta$ 处各方向纯态的混合。由 Gibbs 变分原理，在 $\beta_\epsilon$ 先取任一方向 $n\in S^{N-1}$ 的各向同性纯态作比较。对改变后的最优平移不变态 $\mu_\epsilon$，其原各向同性变分值不超过原压强，故其所取一阶扰动均值不小于该比较态。给定方向的比较态连续，由[平移遍历态的紧性及方向分类](../../../ising-to-o-n/work/continuity/sphere.md#结论的传递)。送极限时，共同变温项不依赖方向，余下要最大化
$$
                     B|n_P|^2+mH n_Z .
$$
因此混合限在 $n_Z=z_*=\min(1,mH/(2B))$，其余被动分量为零。由体压强的支撑面描述，活动磁化的上极限至多为 $m\sqrt{1-z_*^2}$。

反向先取每个参数的一个无活动场偶周期聚点 $\pi_\epsilon$。任一固定边长 $s$ 立方体 $D_s$ 上，
$$
           \pi_\epsilon |\bar P_{D_s}|^2
                    \le \mathcal M(\gamma,\kappa,u,h)^2+C/s
$$
由[零模割线与非零频红外](../stream/transfer.md#用局部平方读出体磁化)。在一份子列混合极限上再送 $s\to\infty$，左边趋于 $m^2(1-z_*^2)$。这证明 (1)，没有直接对右导数交换两个趋零参数。

## 在斜率零附近读方向

若 $H=0$，只要 $B>0$，任意正的易面强度比例都选出全长活动磁化。更一般地，设 $h=0$，$\gamma-\kappa+u\downarrow0$，$\kappa\to\beta$。归一化取 $\epsilon=\gamma-\kappa+u$ 并抽系数子列，得
$$
         \lim \mathcal M(\gamma,\kappa,u,0)=m_*(\beta).
$$
若 $\beta$ 无序，相同的等式也成立，由同温唯一性与支撑面上界即可。

只变活动键时，取 $\kappa=\beta$、$\gamma=\beta+q$、$u=0$。定义
$$
       A_h(\beta)=\inf\{\gamma\ge\beta:
                                    \mathcal M(\gamma,\beta,0,h)>0\},
                         \qquad Q_h(\beta)=A_h(\beta)-\beta .
$$
[真实小场比较](../stream/torque.md#实际参数带)与 (1) 立即给
$$
 \boxed{\quad
       \frac1{6m}\le\liminf_{h\downarrow0}\frac{Q_h(\beta)}h
           \le\limsup_{h\downarrow0}\frac{Q_h(\beta)}h
                                      \le\frac{m}{6b_1}.
       \quad}                                                       \tag{2}
$$
这里的下界是实际无序，不只是活动磁化趋零。上界取 $q/h>m/(6b_1)$ 后活动磁化有固定正底。两侧都不需要关于被动场的连续转变假设。当 $\beta$ 无序时，$h^{-1}Q_h(\beta)\to\infty$，更有
$$
           Q_h(\beta)\ge c_d h^{1-1/d} \quad (d>135/7)
$$
在固定正紧温区一致，允许 $Q_h=\infty$。因此每个各向同性点的有序性都可用 $Q_h/h$ 的有界性判定。

式 (1) 确定了磁化有固定下界的阈值斜率。尚未由此排除 $0<Q_h/h<m/(6b_1)$ 的极限斜率，即在极限磁化为零一侧还保留正但趋零的磁化。
