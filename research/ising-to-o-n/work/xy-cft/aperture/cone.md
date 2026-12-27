# 以全正 Gram 归一的非负目标

**有限图推导，待复核。** 对[逐行最优目标](defect.md)改在非负锥上优化，只用全正的内积。内积的导数不再需要上界。额外费用变成行值本身的平方，还可以只在该行的最优目标给出负点积时支付。

## 目标和重设

承接[投影公式 (1)](orthogonal.md#一步和整路)的同一对模型和符号。下标 $V$ 表全体内点，取
$$
       v_i(p)=
       \sup_{\substack{f\in\mathbb R^V,\ f\ge0\\
                              \|f\|_{G(p)}=1}}
                        D_{if}(p),\qquad i\in V\cup B .
$$
每个目标在 $B$ 上取零。$0\le v_i\le2$，因 $0\le D_{if}\le2G_{if}\le2$。若 $v_i>0$，有唯一最优目标 $F_i$；严格凸单位球内两份不同解的中点仍可放大，故唯一。若 $i$ 是内点，则 $(F_i)_i=0$，因为 $D_{ii}=0$，减掉正的第 $i$ 项不改分子而会严格减小分母。对于 $v_i=0$，以下把 $b_i$ 取零。

记当前的最优目标和各核都在同一幅度上，令
$$
       a_i=G_{iF_i},\quad
       b_i=(-g_{i F_i})_+=(v_i-a_i)_+,\quad
       w_i=b_i^2+2a_i b_i=(v_i^2-a_i^2)_+ .
$$
因为 $a_i\ge v_i/2$，
$$
     0\le w_i\le 3v_i^2/4,\qquad
            \|F_i+b_i e_i\|_G^2=1+w_i\qquad(i\in V).
$$

## 正路上界

对 $i\in V$，把 $p_i$ 乘 $r$，新图记为 $p'$。写 $c_{ik}=p_i p_k J_{ik}$，右端均在新图上计算。则几乎处处
$$
   \boxed{\qquad
       \frac{\partial_r(r Z_+(p')v_i(p'))}{r Z_+(p')}
                \le \sqrt{1+w_i(p')}\sum_k c_{ik} v_k(p') .
        \qquad}                                                     \tag{1}
$$
证明。$v_i$ 为固定欧氏球面非负部分上光滑商的最大值，分母由固定有限图的正定性有统一正下界，故 $v_i$ 是 Lipschitz 函数。在正值可微点，以当前最优目标作固定方向代入，方向上的商与最大值接触，故导数相同。按[一步积分前的方程](orthogonal.md#一步和整路)，左端等于
$$
    \sum_k c_{ik}\!\left[D_{kF_i}-D_{ki}g_{iF_i}\right]
                     -\tfrac12 v_i F_i^{\mathsf T}\dot G F_i .
$$
最后一项非正，因为各键随 $r$ 非降，全正外角时 $G$ 的各项按 Ginibre 非降，而 $F_i$ 非负。方括号至多为 $D_{k,F_i+b_i e_i}$，再将其目标按 $G$ 归一即得 (1)。在零值可微点左端为零，故同样成立。

积分并迭代，在[全正路径](orthogonal.md#一步和整路)上得
$$
     \boxed{\qquad
       v_x(\mathbf1)
         \le 2m_x(\mathbf1)
                E_{\Pi_x}\exp\left(\tfrac12
                             \sum_a w_{i_a}(p_{a+1})\right).
            \qquad}                                                \tag{2}
$$
每步的 $\sqrt{1+w_i}$ 不超过二，故余项仍由阶乘控制。改用指数是在取完整路径以后。$m_x=0$ 时左端也为零。由[自由辅助角检验](orthogonal.md#一枚自由辅助角的检验)，若 (2) 中的指数平均再按 $\Pi_t$ 和 $dt$ 平均至多为 $C K^\sigma$，$\sigma<\alpha$，已足够。此处 $D_{x\star}\le v_x$ 是因为 $e_\star$ 就是非负单位目标。尚未估得此阶，尤其不能用每步有界直接求和。
