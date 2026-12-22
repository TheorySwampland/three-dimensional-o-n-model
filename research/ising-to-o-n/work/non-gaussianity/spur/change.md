# 从纵向实场桥换回无场的多项式费用

**研究推导，待复核。** 接[实场下的前缀集中 (1)](../amplitude/transverse.md)。本页的无场误差只取**同一窗二点超过初值的部分**，不需余图的确定性单调。只要它够小，从有场换回无场的费用对场强是多项式。

任意整数 $N\ge2$、有限零场球面铁磁图。用实际半径的单实轴规范 $V_q(g,h)=\langle X_g X_h\rangle_q$。取 $w,f\ge0$，$V_{q_0}(f,f)=1$，$V_{q_0}(w,f)>0$。按所引实场桥定义 $\mathbb P_t$，$\mathbb P_0$ 是无场普通桥，$s=t^2/2$。记
$$
  V_q=V_q(f,f),\quad d_q=V_q^2-\langle X_f^4\rangle_q/3,\quad d=d_{q_0}.
$$
$q_*$ 表走完后的平方半径，$q_\tau$ 表任一前缀后的平方半径。令
$$
   \epsilon=\sqrt d+\mathbb E_0(V_{q_*}-1)_+,\qquad
   \beta=\epsilon\log(e+1/\epsilon).
$$
$\epsilon=0$ 时按连续性取值。则
$$
 \boxed{\quad
     \mathbb E_0 d_{q_*}+\mathbb E_0(V_{q_*}-1)^2\le C\beta,\qquad
     \|\mathbb P_t-\mathbb P_0\|_{\rm TV}
                          \le C(s\epsilon+s^2\beta).
 \quad}                                                            \tag{1}
$$
总变差距离取事件差的上确界。特别是沿 $d\to0$ 的图列，$\mathbb E_0(V_{q_*}-1)_+\to0$ 时，所有固定场的整桥密度都趋一，并能同步让 $t$ 增长至 $o(\beta^{-1/4})$。允许起始外端响应任意弱。

## 只用末态的证明

读全过程的一根实磁腿，对任意 $k\ge1$ 有
$$
      \mathbb E_0\frac{\langle X_f^{2k}\rangle_{q_*}}{(2k-1)!!}
         =\frac{\langle X_w X_f^{2k+1}\rangle_{q_0}}
                    {(2k+1)!!V_{q_0}(w,f)}
         \ \in\ [1-k\sqrt d-\tbinom k2 d,1]
$$
由[一根外腿的高阶估计](../amplitude/tilt.md#一根外腿的高阶相对估计)及[后验恒等式 (2)](../amplitude/transverse.md#精确的后验与两条解析界)。因此
$\mathbb E_0|V_{q_*}-1|\le2\epsilon$，条件 Jensen 给
$\mathbb E_0 V_{q_*}^k\le(2k-1)!!$，从而 $V_{q_*}$ 有统一的指数尾。将平方偏差截于 $V_{q_*}=C_0\log(e+1/\epsilon)$，取 $C_0$ 充分大，得 (1) 中的平方估计。再用 $k=2$ 即得亏损估计。

记 $P_q(t)=\langle e^{tX_f}\rangle_q$。按零点乘积，
$$
      s V_q-\tfrac12 s^2 d_q\le\log P_q(t)\le s V_q .
$$
这是逐个因子使用 $u-u^2/2\le\log(1+u)\le u$。而密度 $R=d\mathbb P_t/d\mathbb P_0=P_{q_*}(t)/\mathbb E_0 P_{q_*}(t)$，上面的全阶矩给 $\mathbb E_0 P_{q_*}(t)\le e^s$。故从**无场**积分
$$
      \mathbb E_0(1-R)_+
            \le s\mathbb E_0(1-V_{q_*})_+ +\tfrac12 s^2\mathbb E_0 d_{q_*}.
$$
右侧也上界相对熵 $\operatorname{Ent}(\mathbb P_0\mid\mathbb P_t)$。这一步避免了以 $e^s$ 乘实场坏事件的概率。

## 全部前缀

记 $\zeta=\sup_\tau(V_{q_\tau}-1)_+$。若还对这个上冲有控制，则对任意 $a>0$，有
$$
 \begin{aligned}
 \mathbb P_0\{\sup_\tau |V_{q_\tau}-1|>a\}
      &\le\mathbb P_0\{\zeta>a\}+C\epsilon/a,\\
 \mathbb P_0\{\sup_\tau d_{q_\tau}>a\}
      &\le \mathbb P_0\{\zeta>\min(1,a/6)\}+C\beta/a .
 \end{aligned}                                                       \tag{2}
$$
事实上在任一活动端给定前缀，剩余桥仍有上一节的 $k=1,2$ 上界，按当前 $V_{q_\tau}$ 不归一时给
$$
       V_{q_\tau}\ge \mathbb E_0[V_{q_*}\mid\mathcal H_\tau],\qquad
       V_{q_\tau}^2-d_{q_\tau}
           \ge\mathbb E_0[V_{q_*}^2-d_{q_*}\mid\mathcal H_\tau] .
$$
第二个上界用[两侧交错 (4)](../../large-charge/uniformtilt.md#保留两侧的交错)，单腿多项式的各个逆平方根参数不超过真空相应参数，故任意非负阶系数不超过归一的真空系数。任意分量及非负混合 $w$ 用[单方向交错 (3)](../traceaxis/tilt.md#与普通源相同的交错)。在末态本身两式取等。由第一节，
$\mathbb E_0|V_{q_*}^2-d_{q_*}-1|\le C\beta$。对末态两项绝对误差的条件期望使用非负鞅极大不等式即得 (2)。

仍取所引[横向二点](../amplitude/transverse.md) $C_q(g,h)=\langle Y_gY_h\rangle_{q,t f}$。直接由 (1)，对任何 $|g|,|h|\le f$，
$$
 \mathbb P_0\{\sup_\tau|C_{q_\tau}(g,h)-C_{q_0}(g,h)|>a\}
     \le C e^{-c t^2a^2/(1+a)}+C(s\epsilon+s^2\beta).              \tag{3}
$$
此处路径已无场，读数仍有场。

## 横向读数本身的去场

当 $2\le N\le4$，两块各至多二维。给定两块振幅，分开纵横两组，故 $e^{t X_f}$ 的条件期望和各个 $Y_iY_j$ 的条件期望随振幅表反向单调。由[振幅 FKG](../amplitude/tilt.md) 及 Ward 恒等式，逐项取绝对值给
$$
     |V_q(g,h)-C_q(g,h)|\le V_q-C_q(f,f)
          =V_q-\frac{1}{t}\partial_t\log P_q(t)
          \le s d_q .                                               \tag{4}
$$
最后一步仍是逐个零点因子。故若 $\epsilon\to0$，$\zeta\to0$ 依概率成立，则先固定 $t$ 再让 $t\to\infty$，由 (2)–(4) 得任意固定受控探针在无场桥的全部前缀同时恢复无场值。三、四分量时[两次条件一访](flow.md#估计式)提供一个上冲的充分条件。这里没有从 $d\to0$ 单独推出该条件。
