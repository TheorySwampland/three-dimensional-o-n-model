# 用和的观测预测两端之差

## 一　一个无条件预测界

在紧集 $E\subset\mathbb R^d$ 上取[配平差](action.md#记号) $S(p,q)$，核为 $e^{\beta x\cdot y}$，$\beta>0$。令 $(X,Y)$ 服从两边缘之间的最优耦合。用独立标准布朗运动观测两者之和，
$$
         T_t=t\sqrt\beta(X+Y)+W_t,\qquad
         d_t=\mathbb E[\sqrt\beta(X-Y)\mid T_t].
$$
则
$$
 \boxed{\qquad
                \int_0^1\mathbb E|d_t|^2dt\le 2 S(p,q).
 \qquad}                                                             \tag{1}
$$
这估计的是用实际和观测预测出的差。没有先固定某一端，也没有用两端自身的输运不等式。

### 有限步的形式

令 $A_1,\ldots,A_m$ 为任意实矩阵，列数均为 $d$，且 $\sum_i A_i^*A_i=I_d$。给定 $X,Y$ 依次观测
$$
    Z_i=A_i\sqrt\beta(X+Y)+G_i,\qquad
           \mathcal F_i=\sigma(Z_1,\ldots,Z_i),
$$
$G_i$ 是相应维数的独立标准高斯。则
$$
 \boxed{\quad
    \sum_{i=1}^m\mathbb E\big|
       \mathbb E[A_i\sqrt\beta(X-Y)\mid\mathcal F_{i-1}]\big|^2
                       \le 2 S(p,q).
 \quad}                                                              \tag{2}
$$
特别可以按任意顺序读入不交格点组，每一项都在读入该组前预测。如果只取两个组，先完整读取某个子空间上的和观测，就能控制给定此读数时在正交补上的两端均值差。

### 证明

叠起 $A_i$ 得到等距嵌入 $A$。以标准高斯 $\varphi$ 为参考，写
$$
             k(x,z)=\exp\{\sqrt\beta Ax\cdot z-\beta|x|^2/2\}.
$$
则 $\int k(x,z)k(y,z)d\varphi(z)=e^{\beta x\cdot y}$。将各 $Z_i$ 叠成 $Z$，它正是由此分解抽出的中间变量。对边缘为 $q$ 的 $Y$ 与任意变量 $H$，记 $\rho_H$ 为 $H$ 的律，按[中点平分熵](../center-plane/geodesic.md#平分熵)写
$$
 L_q(Y,H)=\int\log
      \frac{d\operatorname{Law}(Y\mid H=h)}{k(\cdot,h)d\alpha_q}(y)
                      \,d\operatorname{Law}(Y,H)
                       +\tfrac12D(\rho_H\Vert\varphi) .
$$
这里 $\alpha_q$ 是当前核的自耦合配平测度。$L_q$ 非负，因为它是给定 $H$ 的条件相对熵加中点边缘相对熵的一半。实际耦合下
$$
             S(p,q)=L_p(X,Z)+L_q(Y,Z).
$$

令 $V_i$ 为 $\mathcal F_{i-1}$ 可测的有界向量，叠成 $V$。三角变换 $H=Z+V$ 可逆且保持 Lebesgue 测度。这只要从首个坐标组开始逐个还原原读数，对积分则从末组起逐个平移。因而条件律对数项中只需改变 $-\log k$，高斯相对熵中只需改变二次项，得到
$$
 \begin{aligned}
  0\le L_q(Y,H)
   &=L_q(Y,Z)-\sqrt\beta\,\mathbb E[AY\cdot V]
                   +\tfrac12\mathbb E[Z\cdot V]+\tfrac14\mathbb E|V|^2\\
   &=L_q(Y,Z)+\tfrac12\sum_i\mathbb E\left[
           V_i\cdot\mathbb E[A_i\sqrt\beta(X-Y)\mid\mathcal F_{i-1}]
                                   \right]+\tfrac14\mathbb E|V|^2 .
 \end{aligned}
$$
末步用 $G_i$ 与 $\mathcal F_{i-1}$ 独立。取 $V_i$ 为中间条件期望的负值，给出 (2) 左侧至多 $4L_q(Y,Z)$。在 $p$ 侧用相反的平移，再把两式平均，得 (2)。

令 $A_i=m^{-1/2}I_d$，则 $Z_i/\sqrt m$ 可取为 $T$ 在均分时刻的增量。给定时刻 $t$ 之前的轨道，对端点对的后验与只给 $T_t$ 相同，因为轨道相对零漂移布朗运动的密度只读该时刻。因此 (2) 是 (1) 中积分的左端和。后验以有界支撑的信号乘指数权给出，故 $d_t$ 有连续有界版本。令 $m\to\infty$ 得 (1)。

## 二　任意一对相邻中点的后果

在[真实三层](action.md#结论) $p,q,r$ 上，分别用上一节的方式观测 $(X,Y)$ 和 $(Z,Y')$，两个 $Y$ 的边缘均为 $q$。用同一布朗运动以各自的后验漂移生成两条轨道，即
$$
 dT_t^\pm=dW_t+b_t^\pm dt,\quad
 b_t^-=\mathbb E_-[\sqrt\beta(X+Y)\mid T_t^-],\qquad
 b_t^+=\mathbb E_+[\sqrt\beta(Z+Y')\mid T_t^+].
$$
此处的后验均值按各自单独的信号观测模型计算。每条轨道的边缘正确，且各自的预测在同一滤过下为鞅，论证同[同步观测](../center-plane/geodesic.md#给定共同中层的同步观测)，这里省掉初始时给定的 $Y$。只在终点补入两对真实层，分别按给定 $T_1^\pm$ 后的后验独立抽取。置
$$
     A=\int_0^1\mathbb E|b_t^--b_t^+|^2dt,\qquad
     s=S(p,q)+S(q,r).
$$
则
$$
 \boxed{\qquad
        S(p,r)\le s+\tfrac18 A+\tfrac12\sqrt{As} .
 \qquad}                                                             \tag{3}
$$
这里 $A$ 以不预先固定任何自旋的两条轨道计算。与给定共同 $Y$ 后观测的漂移积分是两个不同的量。

确实，以 $M=(T_1^-+T_1^+)/2$ 作为共同中点。其相对标准高斯的熵至多是两侧终点相对熵的平均减 $A/8$。这是把[平均漂移的熵界](../center-plane/geodesic.md#条件熵还原成无条件熵)用于无初始条件的情形。两端在给定各自的原中点后与 $M$ 条件独立，故改用新中点时两端对先验的条件相对熵不增。将给定 $M$ 的 $X,Z$ 条件律独立拼接，得
$$
        S(p,r)\le L_p(X,T_1^-)+L_r(Z,T_1^+)
              +\tfrac{\sqrt\beta}2\mathbb E[(T_1^--T_1^+)\cdot(X-Z)]
              -A/8 .
$$
用 $d_t^\pm$ 表示两份 (1) 的预测，则 $X,Z$ 的预测乘 $\sqrt\beta$ 分别为 $(b_t^\pm+d_t^\pm)/2$。由鞅性质和 $T_1^--T_1^+=\int_0^1(b_t^--b_t^+)dt$，右端内积项为
$$
        A/4+\tfrac14\int_0^1 \mathbb E[(b_t^--b_t^+)\cdot
                                                  (d_t^--d_t^+)]dt .
$$
由 (1) 有 $\int\mathbb E|d_t^--d_t^+|^2dt\le4s$，故得 (3)。

若固定中心异常且端部量满足 $q_L=O(L\log^2 L)$，由[跨步判据](alternate.md#三一个对所有分解都适用的判据)在几乎全部对数尺度上，$s=o(R_{j-1}-V_0)$，而 $A\ge(8-o(1))(R_{j-1}-V_0)$。于是用和的观测对 $Y,Y'$ 作的两个预测必须相差很大。确切地，其差乘 $2\sqrt\beta$ 后与 $b^- -b^+$ 在 $L^2(dt\,d\mathbb P)$ 中的距离至多 $2\sqrt s$。虽然两个 $Y$ 同律，尚未证明这两个后验过程也在所需尺度上接近。
