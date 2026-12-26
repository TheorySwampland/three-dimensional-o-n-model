# 任意低熵标签和弱记录的每点预测

**研究推导，待复核。** 三维零场最近邻，固定有限 $N\ge3$，最大磁化为零，取唯一平移不变态 $\pi$。在[有限方形割](../nullcone/local.md#定量的有限区域条件)上写
$$
       Y_i=a s_{0,i}+b s_{1,i}+\xi_i,\qquad i\in D,\quad
                 L=\text{边长},\quad A=L^2,
$$
其中 $\xi_i$ 为独立标准正态，$a,b$ 有固定上界。$\sigma$ 是该文盒外资料，亦可用[长侧壁](wall.md)，或同时加上两张距离至少 $h$ 的端面，$2\le h\le L$。一般只需 $\sigma$ 由 $D\times[-h+1,h]$ 之外真自旋给出。

给定 $\sigma,Y$ 依任意核再产生标签 $U$。设
$$
              e=A^{-1}I(U;Y\mid\sigma).
$$
则对某个固定 $\delta>0$，
$$
      \boxed{\qquad
         A^{-1}\mathbb E|\mathbb E[Y\mid\sigma,U]|^2
                       \lesssim (e+h^{-1})^\delta .
          \qquad}                                                   \tag{1}
$$
条件均值可换成 $s_0,s_1$ 中任一层的真自旋。这里允许标签依赖全部割点，并不假设它是各点独立产生的。

## 在许多小盒上共同给定外界

先对一枚真自旋证明
$$
   \mathbb E_\pi |\mathbb E[s_0\mid s_{Q_r^c}]|^2\lesssim r^{-\kappa},
                                                                    \tag{2}
$$
$Q_r$ 为半边长 $r$ 的居中立方体，$\kappa>0$ 取自[整根耦合](../../uniform-phase-diagram/center/hamming.md#结论)。在半边长 $\lfloor r/3\rfloor$ 的立方体 $B$ 给出外界后，条件律与边长相同的周期立方体相比只改变 $O(r^2)$ 条键，故有平均不等点比例至多 $C r^{-\kappa}$ 的耦合。后者自旋均值为零，故在 $B$ 平均的预测平方至多 $C r^{-\kappa}$。对每个 $x\in B$，$Q_r+x$ 包含 $B$，只给 $Q_r+x$ 之外的信息更少，预测二阶矩不增。平移不变性给 (2)，未作任意固定外界下的中心比较。

取任意 $2\le r\le h/4$。按水平坐标模 $2r+2$ 的同余类，把离横边超过 $r$ 的点分组，每组各点在所测层为中心的立方体 $Q_r$ 互不相邻。组内一起给出这些盒的全部外界 $\mathcal B$，它包含 $\sigma$。于是组内中心自旋 $X_j$ 条件独立。链式公式和数据处理给
$$
     \sum_j I(X_j;U\mid\mathcal B)
        \le I((X_j)_j;U\mid\mathcal B)
        \le I((X_j)_j,\mathcal B;U\mid\sigma)
        \le I(Y;U\mid\sigma)=A e .
$$
按 Pinsker，这控制将各 $\mathbb E[X_j\mid\mathcal B]$ 补给 $U$ 后的总平方改变量。原来的各项由 (2) 控制，因为 $\mathcal B$ 是该中心立方体外的部分信息。将补给后预测投回 $(\sigma,U)$，合并各组再付去掉的边带，得到
$$
        A^{-1}\mathbb E|\mathbb E[s_0\mid\sigma,U]|^2
                      \le C(r^{-\kappa}+r^2 e+r/L).
$$
对第一层同理。若 $e+h^{-1}$ 小，取 $r=\lfloor(e+h^{-1})^{-1/4}\rfloor$，其余情形直接用有界性。最后全部噪声关于 $\sigma$ 独立，标准高斯的线性熵界给
$$
        \mathbb E|\mathbb E[\xi\mid\sigma,U]|^2
                         \le 2 I(\xi;U\mid\sigma)\le 2 A e .
$$
大熵时可直接用 $\mathbb E|\xi|^2=NA$。所以 (1) 成立，例如可取 $\delta=\kappa/4$。

## 转动后的弱观测

给定 $\sigma$ 后，记 $p$ 为 $Y$ 密度，$J$ 为同一内部平面的转动生成元。设
$$
       S(Y)=- (JY)\cdot\nabla\log p(Y),\qquad
       V_\lambda=\sqrt\lambda\,Y+\zeta,\quad 0<\lambda\le1 ,
$$
$\zeta$ 独立标准正态。则
$$
    \boxed{\qquad
       \mathbb E\big|\mathbb E[S(Y)\mid\sigma,V_\lambda]\big|^2
                  \le C A\lambda(\lambda+h^{-1})^\delta .
           \qquad}                                                  \tag{3}
$$

为见此，以独立标准正态 $\zeta'$ 取 $V_\lambda=(V_{2\lambda}+\zeta')/\sqrt2$。任取平方可积测试 $F=F(\sigma,V_\lambda)$。对 $Y$ 作旋转分部，再把测试导数移到 $\zeta'$ 上，得到
$$
   \mathbb E[S(Y)F]
         =\sqrt{2\lambda}\,\mathbb E\!\left[
            F\,\zeta'\cdot J\mathbb E(Y\mid\sigma,V_{2\lambda})\right].
$$
可先取光滑有界测试，再以平方逼近。由于
$I(Y;V_{2\lambda}\mid\sigma)\le\lambda\mathbb E|Y|^2\le C\lambda A$
（与独立标准正态比较），用 (1) 和 Cauchy 即得 (3)。

### 允许额外资料

上述证明还给一个带任意标签的版本。令 $U$ 在两份新噪声之前产生，给定 $Y,\sigma$ 时密度为 $w_u(Y)$，关于 $Y$ 光滑，平均 Fisher 信息有限。则
$$
    \mathbb E\Big|
       \mathbb E[S(Y)-(JY)\cdot\nabla\log w_U(Y)
                                    \mid\sigma,U,V_\lambda]\Big|^2
         \lesssim A\lambda(e+\lambda+h^{-1})^\delta .
                                                                    \tag{4}
$$
在各后验上作同一分部，右边改用标签 $(U,V_{2\lambda})$ 即可。左边按给定 $\sigma,U$ 后的角得分理解，补项不可略去。分部先用紧支截断，$Y$ 有有限二次矩，足以使无穷远边界项趋零。若补项仅有一次绝对矩，可先用有界测试得到右侧的平方界。

当 $h\asymp L$ 时，在任意固定 $0<c<\delta/(1+\delta)$ 及 $\lambda=L^{-1+c}$ 上，(3) 给 $O(L^{1-\epsilon})$，$\epsilon=\delta-c(1+\delta)>0$。而[原记录的几何界](../nullcone/speed.md#角度得分)为 $O(L\log L)$。这只控制角得分在弱观测上的投影；提升回原记录还需估计其正交部。
