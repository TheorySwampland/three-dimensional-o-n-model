# 两块不等维时的振幅投影

**研究推导，待复核。** 用[弱观测交叉检验](../../switch/visit/transverse.md)的高斯报告，去掉补反射所需的等维假设。三分量可用一加二。还可在确定剂量下连续作后验重抽，每一步允许不同的轮廓。任意固定步数之后保留的投影有一致正下界。

## 单次报告

有限铁磁零场单位球面图，$N=d+e$，$d,e\in\{1,2\}$。两块各取一色 $X,Y$，写 $z=X+\mathrm iY$，第一块平方振幅 $a_i$，$q_i=a_i-d/N$。用 $f\ge0$ 归一到 $\langle X_f^2\rangle=1$。定义
$$
 \begin{aligned}
    F&=d\,\mathbb E[X_f^2\mid a],&
    G&=-e\,\mathbb E[Y_f^2\mid a],&
    J&=F/d+G/e,\\
    D&=\operatorname{Cov}(F,G)
       =de(1-\langle X_f^4\rangle/3),&
    h_i&=\frac{de}{4N}\langle z_i^2\bar z_f^2\rangle,&
    \Delta&=D\big(1+\log_+(8/D)\big).
 \end{aligned}
$$
$\Delta(0)=0$。这里 $F-G=\mathbb E[|s_f|^2\mid a]$ 是径向读数。给定 $a$ 的两块独立，振幅满足 FKG 格条件，$F,G$ 递增，见[振幅的两块分解](../../os/vector/cluster.md#振幅单调差与正链权)。所以 $D\ge0$，两方差至多八。由[旋转计算](../twoplane/amplitude.md#单个共同纪录)
$$
        \operatorname{Cov}(F,q_i)=\operatorname{Cov}(G,q_i)=h_i.
$$
取有限点集 $I$ 上 $w_i>0$，写 $H=\sum_I w_i q_i$，$\operatorname{Var}H=1$，$L=\sum w_i h_i$。给定确定性轮廓 $r_i>0$，$\sum_I w_i^2/r_i=1$，观测 $O_i=\sqrt{t r_i}\,q_i+Z_i$，$Z_i$ 独立标准正态且独立于原图。用帽表示给定报告后的均值，$g_i^U(t)=\mathbb E\operatorname{Cov}(U,q_i\mid O)$。则
$$
 \boxed{\begin{aligned}
    t\sum_i r_i g_i^F(t)g_i^G(t)&\le C\Delta,\\
    \operatorname{Cov}(\widehat J,\widehat H)
        &\ge \frac{L-C\sqrt{\Delta/t}}{\max(d,e)} .
 \end{aligned}}                                                     \tag{1}
$$
两块等维时第二式的右端可倍增。两块不等维时仅要求两条纵向响应中较小者消失，允许较大者依空间改变身份。

## 两个递增函数的一次投影

先记[一次投影估计](../../switch/visit/iterate.md#高斯一次投影只损失一个对数)的双函数版本。标准高斯向量上的两个坐标递增函数 $u,v$，方差至多八。记一次 Hermite 投影的内积为 $x$。则
$$
      \operatorname{Cov}(u,v)\ \ge\
                       \frac{c x}{1+\log(8/x)}\qquad(x>0).          \tag{2}
$$
确实，取相关参数 $1/2$ 的高斯噪声算子平滑两者，梯度各为 $p_i,q'_i\ge0$，均值各为 $a_i',b_i'$。置 $\alpha=\sum a_i'b_i'=x/4$，两组梯度的平方范数和各至多二。若某个均值为零，忽略该项。余项令 $s_i=\|p_i\|_2/a_i'$，$u_i=\|q_i'\|_2/b_i'$。将平滑后两函数作相关 $r\in[0,1]$ 的高斯插值，其协方差导数为对应梯度乘积和的期望。把相关拆成两份 $\sqrt r$，对中心化部分用 Cauchy，按所引文超压缩及插值，导数至少为
$$
 \begin{aligned}
    \alpha-\sum_i a_i'b_i'\sqrt{(s_i^{2\eta}-1)(u_i^{2\eta}-1)}
       &\ge 2\alpha-\sum_i a_i'b_i'(s_i u_i)^\eta\\
       &\ge 2\alpha-\alpha^{1-\eta}2^\eta,\qquad
                      \eta=2r/(1+r).
 \end{aligned}
$$
在 $0\le r\le c/(1+\log(2/\alpha))$ 上这至少为 $\alpha/2$。积分并用未平滑两函数的相关插值递增即得 (2)。

按[创新表示](../../switch/observation.md#单调的观测表示)，先用 $dL_i=\sqrt{r_i}\,q_i\,du+dB_i^0$ 读到 $t$。后验始终满足振幅 FKG，创新布朗运动 $B$ 的分量增量增大使终端的 $\widehat F,\widehat G$ 均不减。此处只用增量的偏序，漂移 $L\mapsto\sqrt r\,\widehat q$ 逐坐标递增即可。用分段线性插值驱动后取极限，(2) 对这两函数成立。一次投影的内积也收敛，因为投影收缩且两函数在二阶均方收敛。由报告鞅等距，它等于
$$
             x=\int_0^t\sum_i r_i g_i^F(u)g_i^G(u)\,du .
$$
两终端均值的协方差至多 $D$，由后验 FKG。各 $g_i^U\ge0$ 对 $U=F,G$ 随时间不增，因为 $\widehat U,\widehat q_i$ 的各创新系数非负。按 $x\le D$ 与 $x>D$ 分开用 (2) 即得 (1) 首式。于是
$$
    \sum_i w_i\min(g_i^F,g_i^G)
               \le\left(\sum_i r_i g_i^F g_i^G\right)^{1/2}
               \le C\sqrt{\Delta/t}.
$$
另一方面两者都至多 $h_i$。将 $h_i-g_i^F,h_i-g_i^G$ 分别乘 $w_i/d,w_i/e$ 相加即得 (1) 次式。等维时两者相等。

## 按任意次序重抽

在原振幅概率空间写 $P U=\mathbb E[\widehat U\mid a]$。任意一串这样的算子 $P_1,\ldots,P_k$，分别取不同的确定性轮廓 $r^{(j)}$，都满足相同权 $w$ 的归一条件，观测强度为 $t_j>0$。写 $F_0=F$，$F_j=P_j F_{j-1}$，$G,J$ 同。则
$$
 \boxed{\qquad \operatorname{Cov}(J_k,H)
       \ \ge\ \frac{L-C k\sqrt{\Delta\sum_{j=1}^k 1/t_j}}
                        {\max(d,e)} .\qquad}                        \tag{3}
$$
证明中需要把两函数在**不同步**的剩余投影配对。先设所有 $P_j=P$。对任意递增函数 $u,v$，有 $\operatorname{Cov}(Pu,v)\in[0,\operatorname{Cov}(u,v)]$，且 $P$ 保持递增，见[后验重抽](../../switch/visit/iterate.md#迭代后验核)。故对任意 $j,l$，$\operatorname{Cov}(F_{j-1},G_{l-1})\le D$。在第 $j$ 步应用第一节证明的双函数估计，令
$$
        u_{ji}=\operatorname{Cov}(F_{j-1}-F_j,q_i),\qquad
        v_{li}=\operatorname{Cov}(G_{l-1}-G_l,q_i).
$$
则 $u_{ji},v_{li}\ge0$，$t\sum_i r_i u_{ji}v_{li}\le C\Delta$。对 $j,l$ 双重求和，和式中的两组分别望远镜，故
$\sum_i w_i\min(\sum_j u_{ji},\sum_l v_{li})\le C k\sqrt{\Delta/t}$。各和都不超过 $h_i$，等轮廓等强度时于是在 (3) 中可将求和项换成 $1/t$。

变轮廓时，对每对 $j,l$ 取辅助剂量
$\rho_i=\min(t_j r^{(j)}_i,t_l r^{(l)}_i)$。用 $F_{j-1},G_{l-1}$ 作输入、用 $\rho$ 作确定终端剂量时，两组平均后验协方差分别至少为 $u_{ji},v_{li}$。这是因将剂量逐项补到原量时，平均后验协方差不增。同样有 $\sum_i \rho_i u_{ji}v_{li}\le C\Delta$。在每个 $i$ 用 Cauchy 得
$$
 \begin{aligned}
  \sum_i w_i\sqrt{(\sum_j u_{ji})(\sum_l v_{li})}
   &\le \left(\sum_{i,j,l}\rho_i^{jl} u_{ji} v_{li}\right)^{1/2}
            \left(\sum_i w_i^2\max_{j,l}\frac1{\rho_i^{jl}}\right)^{1/2}
    \le C k\sqrt{\Delta\sum_j 1/t_j}.
 \end{aligned}
$$
其中 $\rho_i^{jl}$ 表刚选的辅助剂量。两组总损失各至多 $h_i$，故得 (3)。

## 确定轮廓下的横向平方和

若 $L\ge\ell>0$，则 $D>0$，否则 (1) 首式在 $t\downarrow0$ 与 $L>0$ 矛盾。每个预定轮廓 $r^0$ 在 $T\ge C_\ell\Delta$ 时都有
$$
    \boxed{\quad
       \frac{c_\ell}{\sqrt\Delta}\le
       \sum_i w_i\|\widehat{X_iY_iX_fY_f}\|_2
         \le\left(\sum_i w_i\mathbb E\widehat{X_i X_f}^{\,2}\right)^{1/2}
            \left(\sum_i w_i\mathbb E\widehat{Y_i Y_f}^{\,2}\right)^{1/2}.
       \quad}                                                       \tag{4}
$$
这里上标 $2$ 均在条件均值外面。证明按[后验二点平方和](../../large-charge/postbubble.md#证明)，给出不等维时的改动。(1) 给任意轮廓下 $V(t)=\mathbb E\widehat J^2\gtrsim_\ell 1$，只需 $t\ge t_0=C'_\ell\Delta$。按[旋转](adaptive.md#振幅和旋转)，若 $b_i=2\widehat{X_iY_iX_fY_f}$，则
$$
      V=t\sum_i r_i\mathbb E[b_i\operatorname{Cov}(J,q_i\mid O)],
                  \qquad V^2\le t^2 V'\sum_i r_i\mathbb E b_i^2 .
$$
积分 $t_0\le t\le 2t_0$ 得 $\sum_i r_i\|b_i(2t_0,r)\|_2^2\gtrsim_\ell 1/\Delta$。取 $T\ge4t_0$，以 $a_i=\|b_i(T,r^0)\|_2+\epsilon$，$A=\sum w_i a_i$，$e_i=\min(r_i^0,Aw_i/a_i)$，$r_i=e_i\sum_j w_j^2/e_j$。归一因子在一、二之间，故 $2t_0 r_i\le T r_i^0$。条件均值的二范数随各点剂量不减，遂有 $2A^2\gtrsim_\ell1/\Delta$。令 $\epsilon\downarrow0$ 即得 (4) 左侧。

给定全部振幅后 $X_iX_f$、$Y_iY_f$ 的条件均值非负且反向单调。用报告后的振幅 FKG，得
$0\le b_i/2\le\widehat{X_i X_f}\,\widehat{Y_i Y_f}$。右侧两因子对报告仍反向单调，报告正关联。平方取期望，再对 $i$ 用 Cauchy 得 (4) 右侧。此处不需要两块二点的后验二矩相同。
