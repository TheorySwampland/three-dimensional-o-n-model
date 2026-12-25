# 平面强场的扭角代价

**研究推导，待复核。** 用[撤场后的方向](align.md)和两份圆周给出的配分比较，可以计算原先的场落在一个平面、各处方向不同时的条件配分。再把宏观场的辐角乘任意整数，每一份新场的条件代价仍恰好等于高斯场所需的能量。本页使用 [Regev 与 Stephens-Davidowitz 的格高斯平移不等式](https://epubs.siam.org/doi/10.1137/15M1052226)的同形比较，所需圆周版本在下面直接证明。

## 设定

取[撤场后的方向](align.md#场与重抽)中的三维最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 与可积纪录的纯牛顿平台。隐藏前两根实轴 $X_1,X_2$，给出其余真实坐标 $Z$。记 $\pi_0$ 为这份资料下的无场条件律，即给定逐点半径的铁磁圆周图。

取实平面光滑紧支源 $p$，用复数记平面向量，内积仍为实欧氏内积。写
$$
 \begin{gathered}
     G(x)=|x|^{-1},\qquad \mathcal L=-\Delta/(4\pi),
       \qquad F=Gp=P n,\quad P=|F|>0,\quad |n|=1,\\
     \mathcal E(H)=\frac1{4\pi}\int|\nabla H|^2,\qquad
        D=\mathcal E(F)-\mathcal E(P)=
                    \frac1{4\pi}\int P^2|\nabla n|^2 .
 \end{gathered}
$$
设 $F_j=P n^j$，$j\in\mathbb Z$，则
$\mathcal E(F_j)=\mathcal E(P)+j^2D$。$F_0$ 取沿第一轴的方向。对任意光滑紧支实平面窗 $z$ 记
$$
     X_R(z)=\frac{\sqrt2}{R^3\sqrt{g_R}}
                      \sum_i z(i/R)\cdot(s_i^1,s_i^2),\qquad
     A(z)=t^{-2}\log\pi_0\exp(tX_R(z)).
$$
令 $\mu$ 为原图无场律，$\mu_z$ 为按 $\exp(tX_R(z))$ 倾斜的归一律，$Q_z$ 为其 $Z$ 边缘律，$\pi_z$ 为其给定 $Z$ 的条件律。也可只取各点隐藏平面半径的边缘律，条件配分不会改变。使用**旧源** $p$，即在 $Q_p$ 下研究随机的 $A(z)$。先取有限偶周期图的热力学及格距极限，再送 $t\to\infty$。记 $\langle z,H\rangle=\int z\cdot H$。以下单侧界指相应越界正部趋零，收敛均依概率且在每个固定有限次平均范数中成立。

## 结论

有
$$
 \boxed{\begin{aligned}
       A(p)&\longrightarrow \tfrac12(\mathcal E(F)+\mathcal E(P)),\\
       \langle z,F_j\rangle-\tfrac12 j^2 D-o(1)
          &\le A(z)\le
         \sup_{\substack{H\in\dot H^1\\|H|=P}}
                \left(\langle z,H\rangle
                    -\tfrac12[\mathcal E(H)-\mathcal E(P)]\right)+o(1).
 \end{aligned}}                                                     \tag{1}
$$
从而相对熵满足
$$
 \boxed{\quad
     \frac{\operatorname{Ent}(Q_p\mid Q_0)}{t^2}
                                   \longrightarrow\frac{\mathcal E(P)}2,
 \qquad
    \limsup_{t\to\infty}\limsup_R
        \frac{\operatorname{Ent}(Q_p\mid Q_z)}{t^2}
                                   \le\frac{\mathcal E(Gz-F_j)}2 .
 \quad}                                                             \tag{2}
$$
特别取 $Gz$ 在 $\dot H^1$ 下逼近 $F_j$，后一代价趋零。这里的逼近可以用 $F_j$ 的光滑紧支能量逼近再取 $\mathcal L$。若 $\mathcal L F_j$ 本身是光滑紧支，可直接取 $z=\mathcal L F_j$，两份资料间只得到了所写方向的熵为 $o(t^2)$。没有作总变差或反向熵的推断。

## 给定长度的上界

先证
$$
   A(z)-A(p)\le
      \sup_{\substack{H\in\dot H^1\\|H|=P}}
                 \left(\langle z,H\rangle-\tfrac12\mathcal E(H)\right)
                    -\tfrac12\mathcal E(F)+o(1).
                                                                    \tag{3}
$$
在 $Q_p$ 的资料上用 $\pi_z$ 重抽，所得全图律记为 $\nu$。其密度是
$$
       \frac{d\nu}{d\mu}
          =\frac{\exp(t^2 A(p))}{\mathbb E_\mu e^{tX_R(p)}}
                   \frac{\exp(t X_R(z))}{\exp(t^2 A(z))} .
$$
由反号对称，$A(z)\ge0$。第一因子是旧场密度在给定资料下的投影。
故由 Jensen、Hölder 和固定实磁源的指数矩极限，$\nu$ 的密度二阶矩在固定 $t\ge1$ 的格距上极限至多为 $\exp(C_{p,z}t^2)$。再按资料上 $Q_p$ 概率至少 $\eta>0$ 的任意事件 $B$ 限制并归一，所得 $\nu_B$ 的代价只多 $\eta^{-2}$。

在 $\nu_B$ 下取 $X_R/t$ 的任一子极限 $H$，则有
$$
                   H\in \dot H^1,\qquad |H|=P
                          \quad\text{几乎处处}.
$$
这是[长度约束](align.md#长度约束)的同一论证。具体地，在有限套磁窗上，可用上述密度矩界把格距极限后真实高斯律的尾乘到 $\exp(Ct^2)$，所以计入 $1/t$ 后有一致各阶矩，任一弱极限有确定的能量上界。给出的半径仍能恢复平面的总 Wick 平方。旧场下它除以 $t^2$ 后收敛至 $P^2$，在 $B$ 上限制也如此。为把它传给 $H$，取前 $L$ 个磁高斯坐标逼近，误差在无场高斯律下是标准差 $\epsilon_L\to0$ 的二阶混沌。误差超过 $\delta t^2$ 的原概率至多为 $C\exp(-c\delta t^2/\epsilon_L)$，足以支付密度矩界。逐次极限得到所需长度。这里可按[全图能量上界](align.md#全图能量上界)取可数套磁窗的共同子极限。

沿这些子极限还有
$$
   \liminf \operatorname{Ent}(\nu_B\mid\mu)/t^2
                               \ge \tfrac12\mathbb E\,\mathcal E(H).
$$
确实对有限套实向量窗 $v_1,\ldots,v_L$，含零窗，在熵变分下界中取测试
$$
     \max_{\ell\le L}\left\{t X_R(v_\ell)
                       -t^2\mathcal E(Gv_\ell)/2\right\}.
$$
它的指数在原律下均值的格距上极限至多为 $L$，其在 $\nu_B$ 下的均值除以 $t^2$ 后可直接传给 $H$。取磁窗范数稠密的递增有限套即得。另一方面，上述密度公式给出
$$
    \operatorname{Ent}(\nu_B\mid\mu)/t^2
     =\mathbb E_{\nu_B}\left[A(p)-A(z)+X_R(z)/t\right]
                             -\tfrac12\mathcal E(F)+o(1).
$$
若 (3) 以固定正概率超出固定正量，就用该事件为 $B$，两式结合即矛盾。所有 $A(z)$ 在 $Q_p$ 下有各固定阶一致矩上极限；确实在 $Q_0$ 下 $\mathbb E \exp(t^2 A(z))$ 的格距极限为 $\exp(t^2\mathcal E(Gz)/2)$，再以 $Q_p$ 的密度二阶矩换律，得出所需尾界。这就证明 (3) 的平均范数版本。

## 两份圆周

由 $P>0$ 和空间单连通，可取 $n=e^{\mathrm i\theta}$ 的光滑实辐角。下文只用其整数次幂。
取光滑非负紧支 $w$，$\lambda>0$，记 $A_j=A(\lambda w n^j)$。逐份资料在有限图上都有
$$
               A_{j+k}+A_{j-k}+2A_0\ge 2A_j+2A_k .
                                                                    \tag{4}
$$
这里 $A_0=A(\lambda w e_0)$ 并非 $A(0)$，其中 $e_0=(1,0)$。为证，令 $\mathcal Z(\varphi)$ 为圆周角场指向逐点角 $\varphi$、场强固定为上述 $\lambda w$ 磁单位的未归一配分。指数为
$$
          \sum_{ab}J_{ab}\cos(\omega_a-\omega_b)
                      +\sum_a h_a\cos(\omega_a-\varphi_a)
$$
且 $J_{ab},h_a\ge0$，已吸收各点半径。对两份独立角，把 $\omega^\pm$ 写成 $\alpha\pm\gamma$，可用独立均匀的 $\alpha,\gamma$ 积分，因为这张覆盖映射保持归一 Haar 测度。给两份场角 $\varphi\pm\psi$，两个指数之和为
$$
        \sum_{ab}2J_{ab}\cos(\alpha_a-\alpha_b)\cos(\gamma_a-\gamma_b)
                    +\sum_a2h_a\cos(\alpha_a-\varphi_a)
                                      \cos(\gamma_a-\psi_a).
$$
展开指数，得 $\mathcal Z(\varphi+\psi)\mathcal Z(\varphi-\psi)$ 是 $\varphi,\psi$ 上的实 Gram 核，因每项都是非负权乘同一实积分在两个角表上的值之积，且绝对收敛。
取 $\varphi=(j+k)\theta/2$ 和 $\psi=(j-k)\theta/2$，对这两点和对应的两个对角值用 Cauchy 即得 (4)。

## 把长度上界用满

令 $w=w_L$ 在 $B(0,L)$ 上等于一、处处在 $[0,1]$ 内，且光滑紧支。用完格距和 $t$ 极限后，再先送 $\lambda\to\infty$，最后送 $L\to\infty$。记 $W_L=\int w_L P$，
$$
                  C_j=A_j-A(p)-\lambda W_L+\mathcal E(F).
$$
由 (3)，
$$
      C_j\le\frac12\mathcal E(F)
         -\inf_{|H|=P}\left[
             \frac12\mathcal E(H)
                +\lambda\int w_L(P-H\cdot n^j)\right]+o(1).
$$
积分非负。右侧下确界在最后两次极限后恰为 $\mathcal E(F_j)/2$。确实可用 $F_j$ 代入得到一个方向。反过来，能量有界的近似极小列局部强 $L^2$ 紧，罚项迫使极限在每个固定球上等于 $F_j$。再用能量下半连续性即可。因此在上述次序下有
$$
                  C_j\le (1-j^2)D/2 +o(1).
                                                                    \tag{5}
$$
另一方面，按旧条件律 $\pi_p$ 用 Jensen，
$$
          A_1-A(p)\ge \pi_p X_R(\lambda w_L n-p)/t
                              =\lambda W_L-\mathcal E(F)+o(1).
$$
最后一步是旧实磁倾斜的高斯极限，在固定 $\lambda,L$ 时用条件 Jensen 传给条件平均。所以 $C_1\to0$。

现在 (4) 以 $j=k=1$ 给出 $C_2+3C_0\ge4C_1$。而 (5) 给 $C_2\le-3D/2+o(1)$ 与 $C_0\le D/2+o(1)$，故两项都取等。再以 $k=1$ 逐项递推，得每个整数 $j$ 都有
$$
                          C_j\longrightarrow(1-j^2)D/2 .
                                                                    \tag{6}
$$
这里 $C_{-j}=C_j$ 由反射对称。上面每一步对固定 $L,\lambda$ 的随机误差都能控制在任意固定平均范数，最后两次极限只涉及 (5) 的确定性误差。

## 去掉辅助强场

先有 $A_0\to\lambda W_L$，这对固定 $\lambda,L$ 已成立。上界由凸性
$$
               A_0\le\pi_{\lambda w_L e_0}
                                     X_R(\lambda w_L e_0)/t
                          \le \lambda W_L+o(1).
$$
最后一步用 (3) 证明中同一重抽律的长度约束和各固定阶矩界。下界则用[撤场后的方向 (1)](align.md#场与重抽)，对任意固定 $\delta>0$，事件
$$
                    X_R(w_L e_0)/t\ge W_L-\delta
$$
在 $\pi_0$ 下的条件概率以 $Q_p$ 概率趋一有正下界。此处可直接用 (1) 的两份条件独立重抽，把事件换成较小的连续截断即可。只保留此事件再让 $\delta\downarrow0$ 给出下界。结合 $C_0\to D/2$ 得到 (1) 首行。代回 (3) 证明 (1) 的上界，且 (6) 给出
$$
                A_j-\lambda W_L\longrightarrow -j^2D/2 .
$$

令 $z_j=\lambda w_L n^j$。对固定 $z$，按凸性，
$$
     A(z)\ge A_j-\pi_{z_j}X_R(z_j)/t+\pi_{z_j}X_R(z)/t
             \ge A_j-\lambda W_L+\pi_{z_j}X_R(z)/t-o(1).
$$
所余一项在上述次序下收敛到 $\langle z,F_j\rangle$。确实对固定 $L,\lambda$，重抽后 $X_R/t$ 的任一极限 $H$ 的长度为 $P$，且由 $\pi_{z_j} X_R(z_j)/t\ge A_j$，
$$
        \mathbb E\int w_L(P-H\cdot n^j)
                     \le [j^2D/2+o(1)]/\lambda .
$$
对 $L$ 大到覆盖 $z$ 支撑，因 $|H-F_j|^2=2P(P-H\cdot n^j)$，这给出所需均值收敛。固定 $L,\lambda$ 的格距和大场极限以后，$\langle z,H\rangle$ 总由 $\int|z|P$ 控制，故也可用任意固定高次平均范数，再用条件 Jensen。这完成 (1)。

最后有精确密度
$$
       \frac{dQ_z}{dQ_0}
                      =\exp(t^2 A(z))/\mathbb E_\mu e^{t X_R(z)} .
$$
取对数代入 (1)，再用磁矩极限和能量配方，得到 (2)。
