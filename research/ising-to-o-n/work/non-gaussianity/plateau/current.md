# 用反向实场控制整行末图磁响应的相对误差

**研究推导，待复核。** 任意有限零场铁磁单位球面图，固定整数 $N\ge2$，$X=\sqrt2s^1$，$Y=\sqrt2s^2$。给非负窗 $f$，按 $f\to f$ 的[普通桥](affinity.md)测度 $\Pi_1$ 读路径，质量 $V=\langle X_f^2\rangle$。记 $q$ 为扣完这条桥的实际剩余平方半径。对纵向实场 $H$，写
$$
    P(H)=\langle e^{X_H}\rangle,\qquad
    R_H=P_q(H)/P(H),\qquad
    m_g(H)=\langle X_g\rangle_H,\qquad
    K_{fg}(H)=\langle Y_fY_g\rangle_H .
$$
按同样记号在余图读 $P_q,m_g^q,K_{fg}^q$，每根磁腿含实际半径，窗不再归一。

## 带场的二次型界

对任一 $t>0$ 和任一实窗 $g$，允许带号，有
$$
 \boxed{\quad
   \int R_{tf}\big(K^q_{fg}(tf)-K_{fg}(tf)\big)^2\,d\Pi_1
        \le \frac2{t^4}
              \left(K_{gg}(tf)-\operatorname{Var}_{tf}X_g\right).
        \quad}                                                      \tag{1}
$$
对 $g\ge0$ 右侧至多为 $2K_{fg}(tf)^2/t^2$。特别当 $\int R_{tf}d\Pi_1=K_{ff}(tf)$ 有正下界，条件二点在带场桥上按自身的原图幅度有 $O(1/t)$ 的相对二阶范数误差，即使 $K_{fg}(tf)$ 任意小。不同的 $g$ 共用一份桥。(1) 是整张矩阵的二次型序，没有声称按样本逐点选窗也有同样的相对误差。

取 $H_\pm=u g\pm t f$。由[亲和度证明的微分项](affinity.md#只跟踪一根带微分的交替路)，
$$
          \int\sqrt{R_{H_+}R_{H_-}}\,d\Pi_1
              \ge \frac{m_f(H_+)-m_f(H_-)}{2t}.
$$
具体只须在两份高斯张量中同时加来自 $u g$ 的相同实平移，微分仍沿 $f$，末端相减剩 $2t$ 倍原方向。正则化时的外部指数及其导数在极限仍消失。任一 $H$ 下 $\int R_H\,d\Pi_1=K_{ff}(H)$，用两枚横腿不接磁源。故
$$
 \int(\sqrt{R_{H_+}}-\sqrt{R_{H_-}})^2\,d\Pi_1
   \le K_{ff}(H_+)+K_{ff}(H_-)
                   -\frac{m_f(H_+)-m_f(H_-)}t
   =-\frac ut\left(K_{fg}(H_+)-K_{fg}(H_-)\right),
$$
末步由转动 Ward 等式 $m_f(H)=K_{fH}(H)$。两边除以 $u^2$ 再送 $u\to0$，由整体反号对称，左侧给
$$
              \int R_{tf}\big(m_g^q(tf)-m_g(tf)\big)^2\,d\Pi_1 .
$$
右端为 $-2\partial_u K_{fg}(tf+ug)|_{u=0}/t$。再用
$m_g(tf+ug)=t K_{fg}(tf+ug)+uK_{gg}(tf+ug)$ 求导，以及 $m_g^q(tf)=tK^q_{fg}(tf)$，得到 (1)。最后当 $g\ge0$，$\langle X_g^2-Y_g^2\rangle_{tf}=2\langle z_g^2\rangle_{tf}\ge0$，这里 $z=s^1+\mathrm i s^2$，见[同号导数](row.md#有限图)。故括号至多为 $m_g(tf)^2=t^2 K_{fg}(tf)^2$。

## 无场时的任意弱探针

现在 $V=1$，写 $d=1-\langle X_f^4\rangle/3$。对 $g\ge0$，$W=K_{fg}(0)>0$，令
$$
        \epsilon_g=1-\frac{\langle X_g X_f^3\rangle}{3W} .
$$
则 $0\le\epsilon_g\le\sqrt d$，并有
$$
 \boxed{\quad
     \int\left|\frac{K_{fg}^q(0)}{W}-1\right|\,d\Pi_1
          \le C\big(\epsilon_g^{1/3}+d^{1/4}\big)
          \le C' d^{1/6}.
        \quad}                                                      \tag{2}
$$
特别地，对 $f=\sum_i g_i$ 的任意非负分拆，按 $W_i=K_{fg_i}(0)$ 计，$\sum W_i\epsilon_{g_i}=d$。因此即使分拆成全部单点，(2) 中未除 $W_i$ 的绝对误差之和也至多为 $C d^{1/4}$。

由[单弱腿的交错及谱表示](../traceaxis/tilt.md#与普通源相同的交错)，
$$
      1-\tfrac12 t^2\epsilon_g\ \le\
       \frac{K_{fg}(tf)}{W}
           =\int \frac{d\pi(y)}{1+t^2 y/2}\ \le\ 1 ,
$$
其中 $\pi$ 是支在 $[0,\sqrt d]$ 的概率，一次矩恰为 $\epsilon_g$，在原点比较 $t^2$ 系数即可。余图上同样有 $K_{fg}^q(0)\ge K_{fg}^q(tf)$。故 (1) 及 $\int R_{tf}d\Pi_1\le1$ 给
$$
      \int R_{tf}\left(1-\frac{K_{fg}^q(0)}W\right)_+ d\Pi_1
                          \le C/t+t^2\epsilon_g/2 .
$$
括号的正部至多为一，按[两个实场的亲和度 (2)](affinity.md#两个实场)及 Cauchy 去掉 $R_{tf}$ 只加 $C t\sqrt d$。另一方面，同窗中三根 $f$ 腿的配对等权给
$$
           \int K_{fg}^q(0)\,d\Pi_1=\frac13\langle X_g X_f^3\rangle
                                   =W(1-\epsilon_g) .
$$
故绝对误差至多为下降部分的两倍。取 $t^{-1}=\epsilon_g^{1/3}+d^{1/4}$ 得 (2)，为零时可送 $t\to\infty$。分拆之和用 Jensen，零响应方向因配对正性无贡献。

这里旧桥仍是 $f\to f$。若把一端也改成 $g$，再去读 $K_{fg}^q(0)$，其相对平均值就要用两条 $f\to g$ 桥的联合质量计算。不能由 (2) 得出该改端后的相对误差。
