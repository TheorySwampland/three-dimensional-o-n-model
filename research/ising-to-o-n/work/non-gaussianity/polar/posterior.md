# 停在活动点时放入一条辅助桥

**研究稿，待复核。** 使用[给定整条桥后的结论](independent.md)，宽纪录，$tX_f$，$G(f,f)=1$。主桥初端 $w\ge0$ 为固定非零光滑紧支窗，末端 $f$。以主桥总质量归一取概率。前缀 $\mathcal H_\tau$ 按[实场下的前缀](../amplitude/transverse.md#窗桥和场)，当前表 $p=q_\tau$，未结束时活动点 $u$，已结束时 $p=q_*$。定义
$$
     m(r)=V_{r,t}(\delta_u,f)=\langle X_u\rangle_{r,t}/t
$$
于未结束时，已结束时对所有 $r$ 置 $m(r)=1$。在当前前缀后抽一条辅助桥 $\gamma$，时间表 $T$。若还要保留原来的未读末端，辅助桥测度自然含有因子
$$
             \frac{m(p-T)}{m(p)} .
$$
分母为零的前缀在主桥律下可忽略。这里的 $u$ 可以随前缀自适应，允许其响应很小。

## 带后验的全部势

对 $g\ge0,\ 0\le h\le C f$ 固定光滑紧支，取[给定整条桥后的结论](independent.md#余图本身的结论)中的辅助桥读数 $A$，包括任意非负紧支势下的全程衰减、两段衰减或二色换色积分，参考值记 $a$。则
$$
 \boxed{\displaystyle
    \sup_\tau\left|\int A(\gamma)\frac{m(p-T)}{m(p)}
                           d\mu_{gh}^{p,t}(\gamma)-a\right|
                 \ \longrightarrow\ 0\quad\text{依概率}.}          \tag{1}
$$
这里取所有实际到达步和末态的上确界，仍先送格距再送纵场。有限阶矩也可用，且可对固定支撑内一族势作一致逼近，例如在一致范数紧集内取上确界。

确实，对任意只依赖辅助桥的 $A$，有严格的后验恒等式
$$
      \int A(\gamma)\frac{m(p-T)}{m(p)}d\mu_{gh}^{p,t}(\gamma)
           =\mathbb E_t\left[
              \int A(\gamma)d\mu_{gh}^{q_*,t}(\gamma)
                                      \,\middle|\,\mathcal H_\tau\right].
$$
给定前缀后在 $p$ 上由 $u$ 读完主桥，再加辅助桥，与先读辅助桥、再在 $p-T$ 上由 $u$ 读完主桥完全相同，用[联合密度](batch.md#多桥的测度)逐项交换即可。右边末态读数由[整条桥的绝对误差](independent.md)给出 $L^1$ 收敛，因主桥初始质量对每个 $t$ 的格距极限为 $G(w,f)>0$。用 Doob 的弱型估计即得 (1)。取有限多个窗同时使用，势的逼近误差至多付相应的紧集总时间矩，仍适用 (1)。

## 去掉后验的一项准确费用

对 $f,f$ 的辅助桥令
$$
        E_\tau=\int\left(\frac{m(p-T)}{m(p)}-1\right)_+
                                        d\mu_{ff}^{p,t} .
$$
则在所有前缀上一致，
$$
   \int\left|\frac{m(p-T)}{m(p)}-1\right|d\mu_{ff}^{p,t}
              =2E_\tau+O(t^{-2}) .                                 \tag{2}
$$
因为[横向二点的后验差 (5)](../amplitude/transverse.md#整条桥上的浓度)适用于任意当前图、任意活动点。故若 $\sup_\tau E_\tau\to0$ 依概率，则对 $g,h$ 都受 $f$ 控制时，(1) 中所有有界辅助桥读数可同时撤去比值。此处该充分条件尚未推出。对单次标记另有[三、四分量的单边估计](../tensor/second.md#三色和四色的后验符号)。

另一个局部费用只考察活动点的纵向方差。作任意有限个指定辅助桥，令 $M$ 为其总质量，$F$ 为盖住各端的固定非负大窗。用[整桥比较 (2)](independent.md#任意额外桥上的边缘一致)的逐图计算，
$$
  \int\left|\frac{m(p-\sum T_i)}{m(p)}-1\right|d\Pi_{\rm aux}^{p,t}
      \le \frac{\sqrt M}{t\,m(p)}
          \left\langle Y_F^{2k}(X_u-\langle X_u\rangle_{p,t})^2
                                               \right\rangle_{p,t}^{1/2}.
$$
$k$ 为辅助桥数，$T_i$ 是各自绝对时间表。活动点微弱时这个逐图界本身不够。以上特意区分了保留未读后缀的后验与直接在 $p$ 上读新桥，两者对全部有界路径读数的距离正是 (2) 左端。
