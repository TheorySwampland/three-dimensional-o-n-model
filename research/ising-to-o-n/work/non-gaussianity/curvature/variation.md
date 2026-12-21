# 整条历史的预测误差与总变差等价

对有界有限维实信号 $S$，取协方差匹配的高斯信号作对照。两者均中心化，协方差记为 $A$。观察 $Y_s=sS+W_s$，在终点 $H$ 的两种律为 $P_H,Q_H$。以下总变差取事件概率差的上确界，记 $d_H=\|P_H-Q_H\|_{\rm TV}$。写
$$
     N_s=\mathbb E[S\mid Y_s]-A(I+sA)^{-1}Y_s,\qquad
      D_H=\int_0^H\|N_s\|^2\,ds .
$$
$D_H$ 是真实观测历史上的随机积分。记 $e_H=\mathbb E_P(1\wedge D_H)$。有绝对常数使
$$
        \boxed{\quad c\,d_H^2\le e_H\le C d_H .\quad}                \tag{1}
$$
因此允许信号维数、先验和终点一起变动时，有两种等价关系
$$
 \begin{aligned}
     d_H\to0&\quad\Longleftrightarrow\quad D_H\to0
                                       \quad\text{依真实概率},\\
     d_H\to1&\quad\Longleftrightarrow\quad D_H\to\infty
                                       \quad\text{依真实概率}.
 \end{aligned}                                                       \tag{2}
$$
这里不要求 $D_H$ 一致可积，也没有用报告律的最坏外场。

## 两次停止

两种试验在给定终点后都有相同的布朗桥，故终点总变差就是整个历史的总变差，终点对数似然比也是历史上的对数似然比。沿真实报告，按[两先验的创新公式](../posterior/trace.md#条件高斯近似)，有
$$
          \ell_s=\log(dP_s/dQ_s)(Y_s)
               = M_s+\tfrac12 D_s,\qquad
          M_s=\int_0^s N_t\cdot d\widetilde W_t,\qquad
                      [M]_s=D_s.
$$
固定体积与终点时，真实先验有界，线性预测至多线性增长，所需二阶矩有限。

停止于首次 $|\ell_s|\ge1$ 或 $H$，记时刻为 $\tau$。停止后的两律总变差不超过 $d_H$。因为 $|\ell_\tau|\le1$，
$$
      \tfrac12\mathbb E_P D_\tau=\mathbb E_P\ell_\tau
         \le C\mathbb E_P|1-e^{-\ell_\tau}|\le 2 C d_H .
$$
同样，$P(|\ell_\tau|=1)\le C d_H$，故 $e_H\le C' d_H$。

反过来停止于首次 $D_s\ge1$ 或 $H$。停后相对熵为 $e_H/2$，由 Pinsker 停后总变差至多 $\sqrt{e_H}/2$。在事件 $D_H<1$ 上已经看到整个报告，另一个事件的真实概率至多 $e_H$，高斯概率至多 $e_H+\sqrt{e_H}/2$。因此 $d_H\lesssim\sqrt{e_H}$，给出 (1)。

## 分离端

由 $1-d_H=\mathbb E_P\min(1,e^{-\ell_H})$，$d_H\to1$ 等价于 $\ell_H\to\infty$ 依真实概率。对任意 $u>0$，有
$$
   P\{\ell_H\ge u,\ D_H\le u\}\le e^{-u/8},\qquad
   P\{\ell_H\le D_H/4,\ D_H\ge u\}\le e^{-u/32}.
$$
第一式用非负指数局部鞅 $\exp(M_s/2-D_s/8)$，第二式用 $\exp(-M_s/4-D_s/32)$，在终点的期望均至多为一。由此得到 (2) 第二行。

## 临界 XY 的位置

取[整盒分离](separation.md)中的三维模型及单尺度增长，$S$ 是归一原始自旋表。若 $\log\Gamma_R=o(\log H)$，$H\le R$，则
$$
             \Pr\left\{\int_{H^{4/5-o(1)}}^H\|N_s\|^2\,ds
                                 \ge H^{2-o(1)}\right\}\to1.        \tag{3}
$$
事实上该文 (2) 后的真实对数似然比下界及上面的第一式给 $D_H\ge u_R=H^{2-o(1)}$ 的概率趋一，必要时把 $u_R$ 缩小到不超过 $H^2$。而 $\mathbb E D_K$ 为两倍匹配高斯相对熵，不超过两倍相对纯噪声的熵。用[纯噪声熵界](renyi.md)得
$\mathbb E D_K\lesssim K^{5/2}+K^2\log(2R)$。取 $K=(u_R/\log H)^{2/5}$，则 $K=H^{4/5-o(1)}$ 且该上界为 $o(u_R)$，故得 (3)。这里的积分对象是均值误差，与[协方差误差积分](score.md)不同。

若还假定 W，且 $A_R=R^{o(1)}$，则对任意固定 $0<\delta<1$，令
$$
             H_R(\delta)=\inf\{H:d_H\ge\delta\}.
$$
必有
$$
              H_R(\delta)\to\infty,\qquad
                        H_R(\delta)\lesssim_\delta\Gamma_R^{10}.
$$
前者由[固定精度下的整盒熵](../posterior/entropy.md)和降精度的数据处理得到。若后一式失败，沿反例列可在 $H_R(\delta)$ 以前选到 $H\le R$ 且 $H/\Gamma_R^{10}\to\infty$，与[保留多项式损失的分离](power.md)矛盾。此定位没有给出匹配的下界速度。
