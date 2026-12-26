# 与初图端点边缘的比较

**研究推导，待复核。** 下文有两种用法。固定条数旧桥时，末图新桥**一个**端点的边缘按总变差回到初图，适合[真面联合筛选](prefix.md)。接近磁极点时，旧桥条数发散，保留相对初图端点的密度紧性。两种估计对任意有限图、任意固定整数 $N\ge2$ 的铁磁球面模型成立，不要求反射。

## 一条旧桥及终点逐项取模

令 $V_q$ 为实际半径下的单色二点型，$V_0$ 为初图，取非负窗 $f$ 满足 $V_0(f,f)=1$，$d=1-\langle X_f^4\rangle_0/3$。对 $0\le w,w',h,k\le f$，用 $\mu_{w,w'}$ 抽普通桥，$q$ 为末图。有
$$
  \boxed{\quad
      \int\sum_j k_j |V_q(j,h)-V_0(j,h)|\,d\mu_{w,w'}
                   \le C d^{1/4}.
  \quad}                                                            \tag{1}
$$
右端不除以两条桥各自的质量。对 $h=f$，把旧桥端权均放大至 $f$，再用[整行相对误差 (2)](../plateau/current.md#无场时的任意弱探针)，取全部单点探针 $k_j\mathbf e_j$ 及 $\sum_j k_j V_0(j,f)\le1$。要点是按 $k_j V_0(j,f)$ 计费的弱腿亏损总和至多 $d$，见该式后关于分拆的结论。

对一般 $h$，把 $V_q(j,h)$ 写成 $V_q(j,f+h)-V_q(j,f)$。第一项的比较可用 $f+h$ 按自身方差规范后重复。确实方差在 $[1,4]$，未归一亏损至多 $16d$，由[受控窗的极化](../spur/mixed.md#同号两腿的双线性型)得到。放大及还原方差只需固定常数。这给出 (1)，允许位置 $j$ 的测试同时读取全部旧路。

对任何固定条数的旧桥、每端都在 $[0,f]$，右边改为 $C_l d^{1/4}$ 仍成立，旧路用指定配对的联合测度 $\Pi_l$。确实沿读路把差望远镜展开。先看最后一步，对前图 $a$ 用 (1)，按 $V_a(f,f)$ 还原单位，得
$$
 C V_a(f,f)^{3/2} d_a^{1/4},\qquad
        d_a=V_a(f,f)^2-\langle X_f^4\rangle_a/3.
$$
按[指定配对 (3)](../arrival/linear.md#结论)及固定阶磁矩，此量积分为 $O_l(d^{1/4})$。对较早的一步，后面各桥的端窗放大到 $f$，在该步末图 $q$ 上余下质量至多 $V_q(f,f)^m$，$m$ 为剩余条数。若 $V_q(f,f)\le2$，按前法即可。其补集上整行绝对差至多 $1+V_q(f,f)$，由同一带权 (3) 控制，费用 $O_l(d)$。方差为零的余表不产生下一条桥。

## 开着少量余场的行

现在按[场路概率](../continuation/hidden/flow.md#加入独立时刻) $\nu=\mathcal B(L)$，即实场 $\sqrt{2L}X_f$ 的全部指定普通桥展开读完后取余表 $a$。写 $\tau=\sqrt d$，$L\tau\le A_0$ 固定，$V_a=V_a(f,f)$。初图及余图的 $f\to f$ 概率边缘为
$$
    \pi_i=f_i V_0(i,f),\qquad r_i=f_i V_a(i,f)/V_a .
$$
$V_a=0$ 时可置 $r=\pi$。只在 $\pi$ 的支撑上比较。则对 $M\ge1$，
$$
 \boxed{\quad
   \mathbb E_\nu\sum_{i:r_i>M\pi_i} r_i
             \le C_{A_0}(M^{-1/4}+\sqrt\tau).
     \quad}                                                         \tag{2}
$$
特别对任意按全表选择的事件 $E=E(a)$，$\pi(E)\to0$ 依概率即推出 $\mathbb E_\nu r(E)\to0$。这里不要求二荷纪录或 $N=3,4$。

取 $0<\delta\le1$，$x=\delta/\tau$，$A=L+x$。从 $\mathcal B(A)$ 读到剩余强度参数 $x$，记已读资料律为 $\rho$。在每份余表上取
$$
       u_i=f_i\langle Y_iY_f\rangle_{a,\sqrt{2x}f},
$$
其中横向 $Y=\sqrt2s^2$，纵向用 $X$。由[整行鞅及二次变差 (2)](../continuation/hidden/flow.md#结论)，
$$
      \mathbb E_\rho u_i^2\le(A/x)\pi_i^2 .
$$
确实初始带场行逐点至多初图零场行，由[弱端实根交错](../plateau/current.md#无场时的任意弱探针)。鞅协方差界中的初图 $D^0_{ii}(A)$ 至多该带场行平方，这是扣去两条同弱端指定桥的非负质量。

仍由交错，逐表有 $0\le u_i\le V_a r_i$。且
$$
    \sum_i(V_a r_i-u_i)=V_a-C_a(x)\le x d_a ,
$$
其中 $C_a$ 是[余图的磁源对数导数](../largefield/remainder.md#图与记号)，末步直接用其乘积公式。按 $\nu$ 取期望，用[末表均方界 (1)](../continuation/hidden/flow.md#结论)，得
$$
          \mathbb E_\nu\|u-r\|_1\lesssim_{A_0}\sqrt\tau+\delta .
$$
对 $E=\{i:r_i>M\pi_i\}$，有 $\pi(E)\le1/M$。把 $r(E)$ 换为 $1\wedge u(E)$ 后，用[余场换律 (5)](../largefield/remainder.md#正余场的比较)，换律费用至多 $C_{A_0}\sqrt\delta$。在 $\rho$ 下由逐项二阶界，
$$
   \mathbb E_\rho u(E)
       \le M^{-1/2}
                \left(\mathbb E_\rho\sum_i u_i^2/\pi_i\right)^{1/2}
       \le (A/(Mx))^{1/2}.
$$
取 $\delta=M^{-1/2}$ 即得 (2)。在换律时先把事件质量截在一，未对两律间的无界函数作总变差估计。

## 强场余表上的双端

最后取[余图端点密度 (1)](density.md#结论及压力推论)的三维 $N=3,4$、W、可积二荷纪录、主窗及 $s$。$\gamma$ 是余表上一条 $f\to f$ 新桥的端点联合概率。将 (2) 用于两枚端点，再用相对自身边缘的界，得
$$
 \boxed{\quad
 \limsup_R\sup_{s\in J}\mathbb E_{\mathcal B_s}
       \gamma\{(i,j):\gamma(i,j)>M\pi_i\pi_j\}
                   \le C_J M^{-1/11}.
 \quad}                                                             \tag{3}
$$
的确，先去掉任一 $r_i/\pi_i>M^{4/11}$ 的端点，剩余部分必有 $\gamma(i,j)/(r_i r_j)>M^{3/11}$。此处 (2) 的 $L=s/(2\tau)$。主窗给 $\pi_i=v_i^2\asymp R^{-3}$，见[主窗逐点上下界](../continuation/link/response.md)。

(3) 还允许把 $\pi_i\pi_j$ 换成初图新桥的联合概率，改变常数即可，因为正主窗及盒内磁核下界给出该概率对 $\pi\otimes\pi$ 的一致下界。这里没有把一个端点的总变差结论 (1) 推广至发散条数，也未证明强场余图的两端联合概率按总变差回到初图。
