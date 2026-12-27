# 长环带的实际概率控制一条完整非磁轨道

**研究推导，待复核。** 固定[同一报告链上的正底环带](optic.md)及其记号。三维临界自由 XY，$P$ 允许任意额外物理荷。$p$ 仍指一份原格真实概率，$q=q_P$ 为报告规则在 $P$ 的不动律。以下 $r=e^t$ 是实际报告链上一层的原格半宽单位，乘任意固定的 $b$ 的整数次幂仍属此链。固定起始阶段与前后各必要层均用同一规则。可取 $S$ 和 $T$ 为 $b$ 的幂，使 $Sr/m$ 确为其中一层。

## 带任意精度的估计

取非磁轨道 $O$，底能 $D$，对任意 $\epsilon>0$ 选固定的 $S,T,K$ 与 $l_t,W_O(t)$。给 $0<\sigma<1$ 后再选定该页的 $m,F$。置
$$
         \Psi_{t,n}=\prod_{i=0}^{n-1} F_{t+i\log K},\qquad n\ge1 .
$$
在趋于 $P$ 的深处或充分小的固定邻域内，所用步均留固定余量，且至少有前向 $2n$ 步时，有
$$
 \boxed{\qquad
    |l_t X|\le\epsilon m_r(X)+
        C_A K^{(2D+1)n}
           \big(\sqrt{p(\Psi_{t,n})}+K^{-An}\big)\|X\|_\infty
                              \qquad(A>0).
       \qquad}                                                       \tag{1}
$$
$X$ 为任意有界实壁输入，亦可先将内读数在该壁作真条件预测。$C_A$ 可以依赖 $P,O,\epsilon,A$，不需依赖 $\sigma,n$。这里的 $l_t$ 是[单轨道的外行](orbit.md#结论)，外测距可预定足够大，并使它在格距极限对径向底能坐标的误差不超过 $\epsilon m_r$。$\epsilon$ 是行精度，与 $n$ 无关。

用 $B_i=A_{t+(i-1)\log K}\cdots A_t$ 表实际正转移，$M_i$ 表 $rK^i$ 壁上的自由一阶。取[对称实部分的乘积 (4)–(5)](ray.md#一维主项的两向乘积)，精度先取为 $\epsilon$ 的充分小固定倍，有
$$
 \big\|l_t^e-a_{2n}^{-1}l_{t+2n\log K}^e B_{2n}\big\|
                 \le C\epsilon',\qquad
         a_{2n}\ge(1-C\epsilon')^{2n}\ge K^{-n}.
$$
这里 $\epsilon'$ 表实际使用的单步精度。转移保正，故对称部输入 $X$ 可用
$$
         M_{2n}(B_{2n}X)\le \|X\|_\infty M_{2n}(B_{2n}1)
$$
直接计费。这样无须为正锥距离支付 $\kappa^{2n}\|X\|_\infty$。对一般 $X$，由单步误差及有限群平均 $P_\Gamma$，
$$
 |l_t X|\le C\{M_1(A_t X)+\epsilon' m_r(X)\}
       \le C'\{|l_t^e P_\Gamma |X||+\epsilon' m_r(X)\}.
$$
确实 $|A_t X|\le|\Gamma| A_t P_\Gamma |X|$，后一项落在对称实部。任意固定符号的取整可在全格中心一致实施。

正向传递的实际乘积按真角条件分隔给出，末 $n$ 枚 $F$ 可直接用一上盖。最初 $n$ 枚的全部支撑在半宽至多 $r K^n$ 的盒内。故
$$
 \begin{aligned}
  M_{2n}(B_{2n}1)
     &\le K^{2Dn}\,m_{r K^{2n}}(\Psi_{t,n})\\
     &\le C_A K^{2Dn}
                \big(\sqrt{p(\Psi_{t,n})}+K^{-An}\big).
 \end{aligned}
$$
末行是[单镜到整壁 (11)](../screen/crossbox.md#任意幂的传递)，私有数先平均，单镜范数至多真实二阶。留出后半段的空白不可省略，因为起始的真实期望与同尺度自由盒的期望之间未给幂次比较。这证明 (1)。

## 在不动律作一端参照时

固定 $1<\rho<\infty,\ a\ge4$，取 $d\downarrow0,\ L=\log(e/d)$。假设在同一实际层及任意固定偏移 $j$ 上，真实字母律 $p_j$ 与 $q$ 的[混合距离](../analytic/duality.md)有
$$
                          d_{\rho,a}(j)\le C_j d.
$$
只用下面选出的某个固定偏移 $j$。给任意 $0<\eta<\rho/2$，所需实际窗口长度可以小于任意预定 $c_*L$，另加固定余量。对任意给定的 $\epsilon>0$ 有
$$
 \boxed{\qquad
          |l_t X|\le\epsilon m_r(X)+C_{\epsilon,\eta}
                        d^{\rho/2-\eta}\|X\|_\infty .
      \qquad}                                                       \tag{2}
$$
这里先取邻域和重启所需门槛，再在其中的晚期实际段使用。对 $c_*$ 的要求可以支付在 $\epsilon,\eta$ 之外。

确实选 $x>0$ 充分小，使
$$
          (2D+1+a\rho/2)x<\eta,\qquad 2x<c_* \log b .
$$
取 $n=\lceil xL/\log K\rceil$，再选 $\sigma$ 足够小使 $\sigma^n\le d^{2\rho}$，最后选 $F,m$。字母恰从 $j=\log_b(S/m)$ 这一固定偏移开始，环带上较粗的格胞全部由共同的随机规则补读，仅需该层半宽 $C_{S,m} K^n$ 的盒。给定此盒后，补读及取值程序相同。写 $\mu=(p_j+q)/2$、$g=(p_j-q)/(p_j+q)$ 限于此盒。对任意如此得到的 $0\le H\le1$，
$$
       p_j(H)\le 2q(H)+2\mu\{|g|>1/3\}
                    \le 2q(H)+C_{S,m,j,\rho,a}d^\rho K^{a\rho n}.
$$
在 $H=\Psi_{t,n}$ 用[不动律算子 (2)](optic.md#结论)，首项至多 $2\sigma^n$。将此式代回 (1)，$A$ 取充分大使 $(A-2D-1)x>\rho$，即得 (2)。

不动律的用途仅在同一个盒上的乘积概率，故若换成另一实际报告链，仅须其对应的 $\Psi_{t,n}$ 概率也有 $O(d^\rho K^{a\rho n})$ 上盖。单次固定环带的 $o(1)$ 期望不够保证这个要求。
