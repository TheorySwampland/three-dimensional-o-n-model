# 真模型的局部中性预测与正窗峰值

研究推导，待复核。取[真实减量带 (A)](../passage/scale.md)的三、四分量，固定[中性响应](budget.md)、[三分量中性响应](../loading/triple.md#真实减轴带)及[真实整球记录](../relay/strong.md#保留整球记录)的共同好参数。记 $\Pi_l$ 为全格真自旋在欧氏开球 $B_l$ 外的投影，$P_x=X_x+\mathrm iY_x$ 是活动复自旋，$g_n=E[P_0\bar P_{ne}]$，$a_n=\sqrt{g_n}$。以 $Y_n$ 表在格长 $1/n$、以 $a_n$ 为单腿单位的磁律。这个单位与方差单位的比沿收敛列有正有限极限，由[相对幂](board.md#传到全格距)及位置比较，在轴向单位距离取小窗夹逼即得。以下提出的共形与伸缩均按此单位重作归一。

## 固定中性词

对[局部中性词](budget.md#结论)或[余轴为符号时的局部中性词](../loading/triple.md#一个任意中性读数)的全格中心化版本 $U$，对任意 $0<\rho<3$，有
$$
  \boxed{\quad
       \|\Pi_l\nabla^\nu U\|_p+
            \|p_l\nabla^\nu U\|_{L^p(P_{S_{4l}})}
                    \lesssim_{U,\nu,p,\rho} l^{-\rho-|\nu|}
                      \qquad(1\le p<\infty).
        \quad}                                                     \tag{1}
$$
$p_l$ 是[被动正壁参考的活动层预测](../relay/power.md)。半径从含有相应差分的充分大固定数起算。局部函数 $f$ 只要求有界可测，常数只需其上确界；固定区域与固定总荷数可共用常数。

先证第一项的二阶、零差分。若 $l^\rho D_U(l)$ 无界，$D_U(l)=\|\Pi_l U\|_2$，就在二进半径上取此前最大且趋于无穷的值，亦可在失败读数上各取一次新最大值。必有 $l\to\infty$。上确界及起始差分固定有界，故按[强二阶记录 (4)](../relay/strong.md#保留整球记录)，在磁收敛列上 $\Pi_l U/D_U(l)$ 的极限为球外磁变量，内部 $O(2)$ 不变、中心化、范数为一。

用球外有限个普通磁点的平滑窗多项式测试，先限于互离窗且窗与单位球互离。内部投影只剩中性 $\pm1$ 荷词的实部。每个 $k$ 腿词的点协方差据[中性响应 (1)](budget.md#结论)及[三分量 (3)](../loading/triple.md#真实减轴带)至多
$$
          C l^{-3}\log^C(2l)\, E\!\prod_{j=1}^k X_{x_j}
                             \lesssim l^{-3}\log^C(2l)\, a_l^k .
$$
这里各点及球心相距 $\asymp l$，末步用普通配对及相对幂。乘以磁单位和体积、除以 $D_U(l)$ 后趋零。固定窗有全部矩及次高斯上盖，故所有有限磁窗多项式在二阶稠密。任意有限乘积又可用互离小窗逼近，先以有限小格细分各窗，去掉取到同格和相邻格的各项，再在各格内磨去贴边部分。在平方的逐对上盖下任两位置过近的代价随网宽趋零，因为 $g_h/g_l\lesssim(l/h)^{2\nu_*}$，$2\nu_*<3/2$。所以极限正交整个球外空间，矛盾。

于是 $t_l(U)\le D_U(l)\lesssim l^{-\rho}$，$t_l$ 为真实整面反射范数。取 $b(l)=l^{-\rho}$ 使用[有限矩传递 (3)](../relay/power.md#结论)即得 (1)。特别相距 $l$ 的两个此类词的协方差为 $O_\delta(l^{-6+\delta})$，由互离球预测和条件独立。这一节没有使用共形点。


## 先固定一对正窗再放大观测半径

令 $\mathcal F$ 为共形磁聚点集，先假定非空。取[首单态的统一界](hull.md#结论)和指数
$$
            d_*=\max_{\Phi\in\mathcal F}d(\Phi)
                         <\rho_0<\rho<\rho'<3 .
$$
在单位球内取两个绕零径向的非零非负光滑窗 $f,g$，支在互离的两薄环，均避开球心。令
$$
      U_s=(s^6g_s)^{-1}\sum_{x,y} f(x/s)g(y/s)
                  \big(\Re[P_x\bar P_y]-E\Re[P_x\bar P_y]\big),
             \qquad D_s(l)=\|\Pi_l U_s\|_2 .
$$
这些读数有一致的全格及当地被动正壁固定阶矩，各阶位置差分乘 $s^{|\nu|}$ 后也有。实际上各腿按绝对值权归一，依次固定半径删去角边、按表序上盖到原表、用全格普通配对。差分全移到窗上。上确界 $O(1/g_s)$ 为固定多项式，且三张坐标镜面皆偶。

取 $s=s_i\to\infty$ 使 $Y_s$ 趋于某个 $\Phi_0\in\mathcal F$。在每个固定 $u\ge2$，
$$
 \liminf_i D_s(us)\ge u^{-d(\Phi_0)}
           c_\varepsilon(\Phi_0)\!
               \int f(x)g(y)|x-y|^{d(\Phi_0)-2\Delta(\Phi_0)}
                                  \,d^3x\,d^3y>0 .                 \tag{2}
$$
由[真球磁柱强投影 (2)](sand.md#结论)与首层配对即得，系数在 $\mathcal F$ 上有一致正下界。对每个**固定** $s$，(1) 用一份介于 $\rho$ 与三之间的幂给 $l^\rho D_s(l)\to0$。选整数 $N=N_i\ge s$，使 $N^\rho D_s(N)$ 达到整数 $l\ge s$ 上确界的至少 $1-1/s$ 倍。由 (2) 固定整数 $u$ 后再令 $u\to\infty$，
$$
                  (N/s)^\rho D_s(N)\to\infty,\qquad N/s\to\infty.
$$
后式还用了一致二阶矩。置
$$
       X_i=U_{s_i}/D_{s_i}(N_i),\qquad
                   A_i(t)=\|\Pi_{\lfloor tN_i\rfloor}X_i\|_2.
$$
则
$$
        A_i(1)=1,\qquad
             \sup_{t\ge s_i/N_i} t^\rho A_i(t)\le1+o(1).           \tag{3}
$$
另有 $\|X_i\|_\infty\lesssim N_i^D$，$D$ 固定。沿子列令 $Y_{N_i}\to P_*$，并使 $A_i(t)$ 在正二进倍率上都有极限 $A(t)$。$P_*$ 必非共形，否则[定号 (3)](crest.md#原格记录)给 $A(2)=2^{-d(P_*)}>2^{-\rho}$。这里无须在 $t>1$ 证明 $A(t)>0$。

## 内端序列

以下只加一个条件
$$
 \tag{T}
   \operatorname{dist}(S_\tau P_*,\mathcal F)\longrightarrow0
                                     \quad (\tau\to\pm\infty).
$$
$S_\tau$ 按 $e^\tau$ 倍观测长度放大后重作磁归一。在实际使用中，若所有聚点都满足 (T)，也自动保证 $\mathcal F$ 非空。取二进 $r_j\downarrow0$，使
$$
       \sup_{0<t\le r_j,\ t\ \mathrm{二进}}
                 t^{\rho'} A(t) = r_j^{\rho'}A(r_j) .
$$
在 $t\le2^{-j}$ 的档上取最大即可，因 $1\le A(t)\le t^{-\rho}$。选子列使 $S_{\log r_j}P_*\to P_-\in\mathcal F$。对每个 $j$、先取 $i$ 充分大，换成 $A_i$ 后在 $s_i/N_i\le t\le r_j$ 仍有相同上界乘固定常数，对全部倍率成立。确实 (3) 在小 $t$ 处直接上盖 $2t^{\rho'-\rho}$，较大处只有有限个二进档，档间用单调性。起始条件中的 $s_i^{\rho'}$ 除以 $(r_j N_i)^{\rho'}D_{s_i}(\lfloor r_jN_i\rfloor)$ 趋零，因为 $(N_i/s_i)^\rho D_{s_i}(N_i)\to\infty$。

故 (T) 下[峰值内段的向量消去 (1)](rudder.md#输入与结论)全部假设满足。特别可在固定 $j$ 先送 $i$，用 $A(r_j)\ge1$ 作分母，再送 $j$。这个次序只需关于单位球以内的正范数。
