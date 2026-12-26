# 自由两端的边观测及端荷预测的分数打包

**有限图推导，待复核。** 与[整数流的相位读数](../screening/theta.md)平行，直接在任意有限铁磁 XY 图上工作。端点不钉住。一个给定的子图只规定哪些边可以观测，先验仍用全图。以下打包控制看完这些边后能预测出的端点相位。最后给出要由此排除[稀疏诱导环](../pruning/dilute.md)还缺的比较。

## 双份角的读数

有限多重图的边集为 $E$，去自环，边权 $J_e>0$，任选定向。对顶点角 $\theta$，记 $z_e(\theta)=\exp(i\nabla_e\theta)$，$X(\theta)=\exp(i(\theta_u-\theta_v))$，$u,v$ 为两个不同顶点。各端预先接线后只算一个点。令 $G_E(k)=\langle X^k\rangle_E$ 为无场自由 XY 的端点磁矩，$\mathcal T_E$ 为两端固定同向时的相对角曲率。置 $t_e=\sqrt{J_e/2}$，$\xi_e$ 为独立标准复高斯，密度 $\pi^{-1}\exp(-|z|^2)$。取

* $\delta$ 为自由 XY 真角，$\alpha$ 为独立的整张乘积 Haar 角，$\beta=\alpha-\delta$。
* 独立抽 $\xi$ 后，读到 $Z_e=t_e(z_e(\alpha)+z_e(\beta))+\xi_e$。

对 $D\subset E$ 记
$$
       a_D=E[X(\alpha)\mid Z_D],\qquad
       A_E(D)=E|a_D|^2 .
$$
读空表时 $A_E(\varnothing)=0$。读全表时
$$
       g_k=E[X(\alpha)^k\mid Z],\qquad E|g_k|^2=G_E(k).
                                                               \tag{1}
$$
事实上给定 $Z$ 后 $\alpha,\beta$ 独立同律，密度对乘积 Haar 正比于
$$
            L_Z(\theta)=
         \exp\left(\sum_e 2t_e\Re(\overline{Z_e}z_e(\theta))\right).
$$
由配平方，似然中两份角的交叉项是 $-2t_e^2\cos(\nabla_e\delta)$，恰与先验抵消。故 (1) 由两份条件均值相乘得到，特别 $a_E=g_1$。只读 $Z_D$ 时，余边的交叉项没有抵消，不能直接以子图重算替代。

## 只对虚部作正交分解

给定实权 $w_D\ge0$ 且 $\sum_{D\ni e}w_D\le1$ 对每条边成立。则以绝对常数有
$$
  \boxed{\quad
       \sum_D w_D A_E(D)
          \ \le\ 2 E\frac{|g_1|^2}{1-|g_1|^2}
          \ \le\ C\mathcal T_E .
  \quad}                                                        \tag{2}
$$

任选 $\alpha,\beta$ 的实代表，置 $\eta=(\alpha+\beta)/2$，$\lambda=X(\eta)$，故 $\lambda^2=X(\alpha)X(\beta)$。写 $g=g_1$，定义实变量
$$
          h_D=\Im(\bar\lambda a_D),\qquad
          h=\frac{\Im(\bar\lambda g)}{1-|g|^2}.
$$
因后验严格正，$|g|<1$。改变半角的代表至多使全体变量同时变号。给定 $\alpha,\beta$ 后，$h_D$ 只用 $\xi_D$ 且均值为零。确实 $a_D$ 在 $Z_e\mapsto z_e(\eta)Z_e$ 下乘 $\lambda$，在 $Z\mapsto\bar Z$ 下取共轭，这从角积分换元得到。把 $\eta$ 转去后每条边的高斯均值都是实数 $2t_e\cos((\nabla_e\alpha-\nabla_e\beta)/2)$。因此虚部对全体噪声取共轭为奇。同理 $h$ 也条件中心化。

在这份给定角的积律中对 $h$ 作正交分解，写为各非空边子集 $S$ 的分量之和，每个分量只用 $\xi_S$，逐个变量平均为零。即对每边分别选平均投影或其正交补，再取张量积。$E[h\mid\alpha,\beta,\xi_D]$ 只保留 $S\subset D$。任一非空 $S$ 给所有含它的 $D$ 计费至多一次，故
$$
                 \sum_D w_D E\!\left[E[h\mid\alpha,\beta,\xi_D]^2\right]
                                                    \le E h^2 .
                                                               \tag{3}
$$
再给定整张 $Z$，用 $E[\lambda^2\mid Z]=g^2$ 得
$$
       E[h_D h\mid Z]=\tfrac12\Re(a_D\bar g),\qquad
       E[h^2\mid Z]=\frac{|g|^2}{2(1-|g|^2)} .
$$
因此 $E h_D h=A_E(D)/2$，且 $E h_D^2\le A_E(D)$。用 Cauchy，再用 (3)，即得 (2) 第一式。以上只须 $h$ 平方可积，下面给出该界。

## 由全部端荷求和

对任意圆周概率律的 Fourier 矩 $c_k$，$|c_1|<1$ 时，
$$
             \frac{|c_1|^2}{1-|c_1|^2}
                           \le C\sum_{k\ge1} k |c_k|^2 .
$$
当 $1-|c_1|^2$ 远离零只用首项。否则取两个独立角作差，由 $1-\cos(ky)\le k^2(1-\cos y)$，对 $1\le k\le[2(1-|c_1|^2)]^{-1/2}$ 有 $|c_k|^2\ge1/2$。对后验用此式及 (1)。

按[两端净流](../pruning/current.md#条件特征函数)的 Fourier 展开，两端接线同向后的端荷概率为 $p_k=p_0G_E(k)$，方差 $\mathcal T_E$。$p_k\le p_0$，在 $|k|\le2\sqrt{\mathcal T_E}$ 内至少有 $3/4$ 的质量，所以 $p_0^{-1}\le C(1+\sqrt{\mathcal T_E})$。于是
$$
       \sum_{k\ge1} k G_E(k)\le
              \frac{\min(\mathcal T_E,\sqrt{\mathcal T_E})}{2p_0}
                    \le C\mathcal T_E .
$$
这完成 (2)。全程允许不同子图在任意顶点或边上相交。

## 仍需控制的条件方差

在三维临界自由 XY 上，若 W、H 成立且 U 失效，则存在完整两端环 $E$ 和其诱导子图 $D$ 的一列使
$$
 \boxed{\quad
       \mathcal T_E\le C,\quad
       G_E(1)\ge G_D(1)\ge c>0,\quad A_E(D)\to0,\quad
       E|g-a_D|^2=G_E(1)-o(1).
 \quad}                                                         \tag{4}
$$
事实上取[稀疏诱导环 (1)](../pruning/dilute.md#稀疏支撑)。各端层上自环全删，其余每条边至少有一端在中间带，选中概率至多 $\rho\to0$。由 (2) 取权为各图的概率除以 $\rho$，得 $E_D A_E(D)\le C\rho\mathcal T_E$。取不超过均值的图。由 H 及固定倍率分片，全环曲率有界。最后一式用条件期望的正交性。

由此，在有界曲率和 $G_D(1)$ 正下界下，只须证明 $A_E(D)$ 不可能趋零。等价地，在全图测量上，扣掉已测子图后不能仍解释端点相位的几乎全部可预测方差。[单份真角的条件余弦](../pruning/posterior.md#三个磁矩)给出了一个充分条件。其协方差符号在有环图上仍待证明。

这里不把 $G_E(1)-G_D(1)$ 当作小量。[端荷饱和](../pruning/current.md#稀疏图的饱和列)可以对指定数目的平移图之并取得近等号，但这些图可能在一条边上的重合数很大。用完整环作全图才可直接在 (2) 中利用所有平移。
