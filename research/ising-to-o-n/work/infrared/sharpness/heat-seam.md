# 在一条真键旁插入热核

固定 $N=d+1\ge2$。取有限零场铁磁图，以 $p,q$ 为指定不同点。在原有作用上加 $J C_{pq}$，$J\ge0$，$C_{ij}=\sigma_i\cdot\sigma_j$。原图可以已有 $pq$ 耦合。记
$$
  G_{ij}=\mathbb E C_{ij},\qquad
  m=G e_p,\qquad g=m_q,\qquad K=G-mm^\mathsf T,\qquad A=-K' ,
$$
撇号对新增的 $J$ 求导。钉住 $\sigma_p=X$ 后，$m$ 为各点沿轴均值，$K$ 是向量协方差的迹矩阵。写
$$
  H_i=\operatorname{Cov}(X_q,X_i)=m'_i,\qquad
  T_i=\mathbb E Y_q Y_i,
$$
$Y$ 为任一垂直轴，均用钉住后的图。特别 $T_p=H_p=0$，
$K e_q=H+dT$ 及 $A_{qq}=2gg'$。

## 热核导数给出微分不等式

另加一颗自旋 $r$，将**新增的** $J C_{pq}$ 换为 $J C_{rq}$，在 $p,r$ 之间用球面热核 $e^{\epsilon\Delta/2}$。记该图点积矩阵在 $\epsilon=0$ 时为 $G_*$，关于 $\epsilon$ 的右导数为 $F$。考虑以下两个输入，均只对 $w^\mathsf T G_* e_p=0$ 的实列检验：
$$
  w^\mathsf T Fw\ge0,\qquad
  w^\mathsf T Fw\ge\frac1d(w^\mathsf T F(e_r-e_p))^2 .                 \tag{1}
$$
第二个较强。[非均匀单环](discrete-loop.md#一条矩阵值谱的行和)已经对 $N\ge3$ 的任意正强度路径和 $J>0$ 证明了第二个。

若在给定 $J>0$ 上有 (1) 的第一个输入，则
$$
               A'+(d/J+2g)A\succeq 2 H H^\mathsf T.
$$
若有第二个输入，则
$$
      \boxed{\quad A'+(d/J+2g)A\succeq 2 H H^\mathsf T+2d T T^\mathsf T .
            \quad}                                                     \tag{2}
$$
事实上，若 $w$ 只支撑在原图，先积掉 $r$。对 $e^{J C_{pq}}$ 作 $\Delta_p/2$，乘子为
$[J^2(1-C_{pq}^2)-dJ C_{pq}]/2$。故在原图块上
$$
      F=-\frac{J^2}2[G''+(d/J+2g)G'] .
$$
此外
$$
          w^\mathsf T F(e_r-e_p)
             =dJ w^\mathsf T T-\frac d2 w^\mathsf T m .
$$
这是对 $(\sigma_r-\sigma_p)e^{J C_{rq}}$ 在 $r$ 点作同样微分再令 $\sigma_r=\sigma_p$。所得向量乘子是
$J(\sigma_q-C_{pq}\sigma_p)-d\sigma_p/2$。热半群展开只用于光滑函数。给任意原图列 $w$，将 $w-(w^\mathsf T m)e_p$ 代入 (1)。此时 $G'$ 的二次型可换为 $K'$，而 $G''$ 的二次型可换为 $K''+2HH^\mathsf T$。它们和 $H,T$ 的 $p$ 坐标行均为零，故最后可改回 $w$。这就给出两个不等式。

若对每个正的 $J$ 都有第一个输入，乘积分因子 $J^d Z(J)^2$ 并从零积分得
$$
              A\succeq0.                                             \tag{3}
$$
这里 $Z$ 是配分，$(\log Z)'=g$。由 $A_{ii}=2m_i H_i$ 和二阶主子式可知，对任意两点 $i,j$，
$$
  \big(\sqrt{m_i H_j}-\sqrt{m_j H_i}\big)^2
    \le \operatorname{Cov}(C_{ij},C_{pq})\le
       \big(\sqrt{m_i H_j}+\sqrt{m_j H_i}\big)^2 .                     \tag{4}
$$
根号中 $m_i\ge0$ 来自球面偶矩展开。$m_i>0$ 时 $H_i\ge0$ 来自 (3)，$m_i=0$ 时由连通性 $H_i=0$。确实 $J>0$，若与 $p$ 连通，可保留一条这样的简单路得到严格正的 $m_i$，若不连通则点积均值在改变 $J$ 时恒零。$J=0$ 可取极限。

## 强辅助边

假设在 $p$ 与图的其余部分之间插入强度 $L$ 的一条边之后，(3) 仍对每个 $L>0$ 成立。具体地保留点 $p$ 作内点，另加根 $r$，将新增测键改接成 $J C_{rq}$，给 $r,p$ 加 $L C_{rp}$，在新图上以 $r$ 作 (3) 的根。则定义
$$
                  D=J(g-JT_q),\qquad R=d(T-H),
$$
有
$$
 D'\ge0,\qquad
 \boxed{\quad
   \left[w^\mathsf T\left(R+\frac JN(R'-d A e_q)\right)\right]^2
                     \le d D'\, w^\mathsf T A w .
       \quad}                                                         \tag{5}
$$
只须考虑 $w_p=0$。钉住 $r$，令 $U$ 为 $p$ 的自旋方向。给定 $U$ 时，以 $U$ 和固定根作为两个端点，夹角余弦为 $c$，记内图对数配分为 $B(c)$。有 $B'(1)=D$，此处 $B'$ 表示对 $c$ 求导。因为转动根方向时只转动 $J$ 场腿，对数配分的角二阶导数是 $-Jg+J^2T_q$。

当 $L\to\infty$，记单点强场 $L$ 的均值为 $\gamma_L$，有
$$
 \begin{aligned}
 \operatorname{trVar}(L U)-L^2(1-\gamma_L^2)&\longrightarrow -dD,\\
 \operatorname{trCov}(L U,S_w)&\longrightarrow d w^\mathsf T(m-J T),\\
 \operatorname{trVar}(S_w)&\longrightarrow w^\mathsf T K w .
 \end{aligned}
$$
第一式由[强短边读数 (2)](angular-laplacian.md#强短边读出的算子)，极限是 $\Delta_U B(1)=-d B'(1)$。第二式在 $U$ 的切向对条件均值求导取迹。确实，强场极限的 $L$ 倍切向协方差矩阵趋于恒等，法向方差为 $O(L^{-2})$，只须对条件均值在根方向作一阶 Taylor。若把两个端点同时转动，均值在每一切向的响应为 $w^\mathsf T m$，单转根的响应为 $Jw^\mathsf T T$，两者之差即为单转 $U$ 的响应。各极限都可同取一阶 $J$ 导数，因条件核同插入有界的 $C_{rq}$ 后均为光滑函数，在紧的 $J$ 区间上有一致的各固定阶角导界。

对 $S_w+bL U$ 应用 (3)，任意实数 $b$ 均可，故代入极限后
$$
     0\le w^\mathsf T A w
       +2 b d\, w^\mathsf T(T-H+J T')+b^2 dD'.
$$
由 $R'-d A e_q=dN T'$ 即得 (5)。

若 (3) 对全部有限图都成立，在 (5) 中令 $J\downarrow0$，原有作用和 $pq$ 原有强度不变，便得到
$$
                w^\mathsf T A w\ge
                  \frac d g\big(w^\mathsf T(T-H)\big)^2\qquad(g>0).    \tag{6}
$$
这比[转角方差等价条件 (3)](variance-turn.md#三种检验等价)的系数还强。因此对所有图检验 (3) 和有符号四阶矩阵正性等价。反向直接去掉该等价条件的非负右侧即可，不连通时由加小场取极限。此处要求全部图，单环中固定一条已有测键时，另将同一耦合分成两条腿再插入辅助边会增加圈数，不能照搬 (6)。但原图是路径、$J$ 是闭合键时，插入上述辅助边仍给单环，故 $N\ge3$ 时 (5) 对这种图确实成立。
