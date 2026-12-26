# 二荷的球面二次型与给定平均能量的最优跃迁

**条件定理，研究推导待复核。** 采用[真二荷的体积分](bulk.md)的全部假设和常数，允许 $q=1$ 或 $2$，$l=L_q<3/2$，$\gamma=l/3$，$\rho=1/(1-\gamma)$。$D$ 为磁场径向能量，$\mathcal H$ 在单位球面的真磁芽上实现，记 $\mathcal E(v)=\|D^{1/2}v\|^2$。有定义于 $\operatorname{Dom}D^{1/2}$ 的连续复二次型
$$
                 \mathfrak m_q=\int_{S^2}O_q(\omega)\,d\omega
$$
其中 $d\omega$ 为概率面积。在有严格缓冲的两端磁词间，此式按分离核理解。二荷时 $2L_2>2$，不使用单张球面上平方可积的二荷磁迹。

取 $A_q$ 为[圆柱强场常数 (2)](bulk.md)，置
$$
                   C_q^*=\rho\,(\rho-1)^{1/\rho-1} A_q^{1/\rho}.
$$
则有精确的变分式和最优常数
$$
 \begin{aligned}
     P_q(\lambda)&=\sup_{\|v\|=1}
                    \big\{\lambda\Re\mathfrak m_q[v]-\mathcal E(v)\big\},
                                      &&\lambda\in\mathbb R,\\
   \boxed{\quad \sup_{\|v\|=1,\ \mathcal E(v)\le E}|\mathfrak m_q[v]|
                    \sim C_q^* E^{L_q/3}\quad} &&&(E\to\infty).
 \end{aligned}                                                      \tag{1}
$$
第一行只取有限能量的向量。两侧都是对整个磁空间，尚未说明极值向量属于两个指定的荷扇区。

记 $E_\Lambda=\mathbf1_{[0,\Lambda]}(D)$，按二次型压缩，则
$$
 \begin{aligned}
     \|E_\Lambda \mathfrak m_q E_\Lambda\|
                       &\le C(1+\Lambda)^{L_q/3},\\
     \boxed{\quad
        f_{j,q}=\langle O_{j-q}(0)O_q(e)\bar O_j(\infty)\rangle
                \le (2C_q^*+o(1))\, L_j^{L_q/3}
                \lesssim j^{L_q/2}.\quad}
 \end{aligned}                                                      \tag{2}
$$
特别使[固定轻荷](satellite.md)中 $q=2$ 的上界降到 $j^{L_2/2}$。这里用了[大荷主项](../current/stereo.md)，$e$ 为任意单位向量。沿 $n\to\infty$、$n=o(j)$ 的短荷段，还有
$$
            \frac1n\sum_{i=1}^n f_{j+iq,q}
                       \le (C_q^*+o(1))L_j^{L_q/3}.                 \tag{3}
$$

## 实源转移

在圆柱段 $0<t<s$ 插入 $\exp(\lambda B_{(0,s)})$，对两端球面磁芽的读数 $v,w$ 定义矩阵元，记相应算子为 $K_s^\lambda$。沿时间使用共形伸缩搬运，内端放 $v$，外端放 $\bar w$。无源时为 $e^{-sD}$。先取有界读数，按[开壳和球面分隔](../../../ising-to-o-n/work/ising-iii/germ.md#正交投影与径向-hilbert-空间)及体窗的局部性，可在任意内截面条件化。由于积分可加且指数有全部矩，关于中间截面反射给正性与自伴性。反复在中间截面用 Cauchy，若 $m=2^a$，则
$$
      0\le (v,K_s^\lambda v)
             \le \|v\|^{2-2/m}
                 \big(\|v\|_\infty^2 E e^{\lambda B_{(0,ms)}}\big)^{1/m}.
$$
令 $m\to\infty$ 得
$$
                          \|K_s^\lambda\|\le e^{sP_q(\lambda)}.     \tag{4}
$$
因而延拓到整份磁空间，条件化给半群律。固定长度下有界端测试可在任意足够高的普通 $L^p$ 范数中逼近，乘实指数后用 Hölder 即可。对 $s\downarrow0$，$B_{(0,s)}\to0$ 于任意固定阶，故在有界测试上弱连续，结合 (4) 和半群律即为强连续。以下用 $(w,K_s^\lambda v)$ 的内积对 $v$ 线性。

## 在一张切面处求导

选稠密子空间 $\mathcal D=\bigcup_{\epsilon>0}e^{-\epsilon D}L^\infty$。径向转移是条件均值，在 $L^\infty$ 上收缩，所以这是线性空间。先送一小段热转移，再用二阶稠密的有界读数逼近，说明 $\mathcal D$ 是 $\mathcal E$ 的型核。对 $\mathcal D$ 内的两端，可以在切面前后留严格空隙。在切面上用一枚球面预测 $Y_r(x)$，其小球仍在空隙中。于是按[球面预测](bulk.md#从真球面的预测构造体随机变量)，单插入矩阵元与更小的 $r$ 无关，随柱坐标连续。它也等于从中间薄层积分除以宽度的极限，只依赖两端向量。以此定义 $\mathfrak m_q(w,v)$，取共轭给反荷的伴随型。

设 $B_s=B_{(0,s)}$。由柱二点的局部幂次，
$$
       E|B_s|^2\le
       \begin{cases}
           C s^2 & (q=1),\\
           C s^{4-2l}& (q=2).
       \end{cases}
$$
二荷时先积角度，用 $\int_0^1 \theta(t^2+\theta^2)^{-l}d\theta
\le C|t|^{2-2l}$。两个指数均严格大于一。与固定柱段的一致高矩插值，可取某个 $p>1$ 使 $\|B_s\|_{2p}^2=o(s)$。故 $E[|B_s|^2 e^{|\lambda B_s|}]=o(s)$。有界两端的二次型可按 $\exp(\lambda B_s)$ 展开至一次，得
$$
        \lim_{s\downarrow0}\frac{(v,K_s^\lambda v)-\|v\|^2}{s}
                      =-\mathcal E(v)+\lambda\Re\mathfrak m_q[v].
                                                                    \tag{5}
$$
由 (4)，右端至多 $P_q(\lambda)\|v\|^2$。整体内部转角让 $\mathfrak m_q[v]$ 乘任意单位复数，故其模也得到同一上盖。取 $\lambda=1$ 并极化，给出到整个型域的唯一连续延拓，保留所有 $\lambda$ 的界。这就证得 (1) 第一行右侧不大于左侧。

若两端是 $\Omega_{j-q},\Omega_j$，可把各端真点放在更远的球内，取该球面上的有界磁代表，空隙转移只需补回各自的本征值因子，见[球面最低层 (5)](../current/boundary.md#球面最低层的上确界)。按真荷分离核，$\mathfrak m_q(\Omega_j,\Omega_{j-q})$ 正是 $f_{j,q}$，角平均未损失因子。

## 在有限长实源中达到变分上确界

固定 $T>0$，令 $v_T=K_T^\lambda 1$，$Z(t)=E e^{\lambda B_{(0,t)}}$。这是两端填满实源后投影到中缝的向量，$\|v_T\|^2=Z(2T)$，并有
$$
                  (v_T,K_s^\lambda v_T)=Z(2T+s).
$$
要在 $v_T$ 上使用 (5)，仍须证明其有限能量和切面配对。给出细节。置
$$
         U_s=\lambda(B_{(-T,0)}+B_{(s,s+T)}),\qquad
         b_T=\int E[e^{U_0}Y_c(0,\omega)]\,d\omega .
$$
$b_T$ 只指单点矩核对其余体变量的积分。固定此一点时，按[最近距离积分 (4)](bulk.md#最近距离的积分常数)把它作为首点，积分其余 $n$ 点的上界至多 $C_T^{n+1}(n+1)^{\gamma(n+1)}$，故实源的指数展开仍绝对收敛。将固定点先平移回柱原时刻，其余源区只改变端点。上述上盖与逐阶的支配收敛给
$$
       \lim_{s\downarrow0}\frac1s E[e^{U_s}B_s]=\Re b_T .
$$
二次余项仍为 $o(s)$，因为 $e^{U_s}$ 有一致的所有固定矩，前节的 Hölder 可把该因子一并计入。于是
$$
       \frac{Z(2T+s)-(v_T,e^{-sD}v_T)}s\longrightarrow\lambda\Re b_T .
                                                                    \tag{6}
$$
$Z$ 的对数在正半轴凸，来自正自伴半群和二分 Cauchy，因有限而有有限右导数。故 (6) 及 $D$ 的谱定理给 $v_T$ 有限能量，且 $Z'_+(2T)=-\mathcal E(v_T)+\lambda\Re b_T$。

再令 $v_{T,\epsilon}=e^{-\epsilon D}v_T$。其球面插入等于前后两段分别移至 $(-T-\epsilon,-\epsilon)$ 和 $(\epsilon,T+\epsilon)$ 的 $b_T$ 公式。确实先截断两段指数，在各自末端芽上条件化，再用严格缓冲内的有界球面代表取点。撤截断用二阶收敛及热转移到型域的有界性。另侧的指数乘积可用 Hölder，单点矩的读法按固定空隙内体窗逼近即可。送 $\epsilon\downarrow0$ 时一侧按型域收敛，另一侧按刚才的绝对可积估计，故 $\mathfrak m_q[v_T]=b_T$。归一化后，
$$
     (\log Z)'_+(2T)
        =\frac{\lambda\Re\mathfrak m_q[v_T]-\mathcal E(v_T)}
                        {\|v_T\|^2}.
$$
随 $T\to\infty$，左侧趋于 $P_q(\lambda)$，由凸性及单位长度极限。变分等式成立。

## 最优幂次与荷段

任意单位态上有 $|\mathfrak m_q[v]|\le(\mathcal E(v)+P_q(\lambda))/\lambda$，$\lambda>0$。取 $\lambda=(E/((\rho-1)A_q))^{1/\rho}$ 得 (1) 第二行上界。反过来，对每个 $\lambda\to\infty$ 选一份第一行中误差至多一的单位态 $v_\lambda$。在 $(1\pm\epsilon)\lambda$ 代入同一份态，再用 (2) 的柱压强主项取两侧差商，先送 $\lambda$ 再送 $\epsilon\downarrow0$，得
$$
  \Re\mathfrak m_q[v_\lambda]\sim \rho A_q\lambda^{\rho-1},
       \qquad
      \mathcal E(v_\lambda)\sim(\rho-1)A_q\lambda^\rho .
$$
把上面的 $E$ 换成 $(1-\epsilon)E$ 再选 $\lambda$ 即得下界。因而最优常数属于平均能量约束。

压缩到 $D\le\Lambda$ 后，用数值半径控制范数至多损失二。取 $v=(\Omega_{j-q}+\Omega_j)/\sqrt2$，只有升荷方向贡献，得到 (2)。再取 $\Omega_j,\Omega_{j+q},\ldots,\Omega_{j+nq}$ 的等权单位和，其能量为 $(1+o(1))L_j$，升荷只接相邻项。得到 (3)。这些上界都没有用随 $j$ 一致的荷谱隙。
