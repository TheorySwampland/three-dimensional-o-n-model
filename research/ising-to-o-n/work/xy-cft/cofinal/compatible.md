# 三个检测端可使用相同精度

**研究推导，待复核。** 对[磁门前缀](circuit.md#前缀约束)作[补片一次不变的变化](../selection/lift.md#允许的变化)。将以下三项误差统一限制在 $\epsilon\in(0,1/4]$ 内，
$$
 \begin{aligned}
       \mathcal C-I(X:Y\mid D),\qquad
           I(X:D)-I(X:Z),\qquad
           I(X:YD)-I(X:YZ),\qquad \mathcal C=\delta_D(A:B).
 \end{aligned}                                                       \tag{1}
$$
普通互信息取给定片为空，允许一端为整外部。任一槽有等距 $V$，在物理真空上产生 $u=V\Omega$，取 $b$ 使
$\operatorname{Re}\langle b,(1\otimes R)u\rangle=0$ 对该槽整个对易子的自伴元 $R$ 成立。令 $\dot\rho_b$ 为保持其它槽读数的矩阵变化，记 $p$ 为累计磁场酉门费用，$\Lambda=1+D_{\rm p}$。

## 结论

有
$$
 \boxed{\quad
     |\partial I_\rho(X:Y\mid Z)(\dot\rho_b)|
          \le C\sqrt\epsilon\big[
            (\sqrt{\log(e/\epsilon)}+(1+p)^{4/3})\|b\|
                                     +\|\Lambda b\|\big].
        \quad}                                                      \tag{2}
$$
这在**所有**满足 (1) 的有隙目标上统一，若 $D$ 为空，(1) 中只用第一项。只有真实等距列和各槽初始辅助的纯性进入证明，无需将给定片检测误差压到 $\epsilon/(1+\log\dim X)$。这里 $b$ 和门的实际作用取在磁空间内，使用物理槽时可以直接假定磁空间为完整物理空间。

## 只测一次变化的分支熵

若 $b\ne0$，令 $v=b/\|b\|$，$E=\|\Lambda v\|$。其在物理因子及原辅助 $\mathcal K$ 上的两份边缘熵都至多 $C E^{2/3}$。事实上它们非零谱相同，由[完整径向热迹 (1)](../copy/purity.md#结论)和相对熵非负，对 $t>0$ 得
$$
                S\le t E+C(1+t^{-2}),
$$
取 $t=E^{-1/3}$ 即可。故对变化分支，同一个槽的输出因子熵至多 $C E^{2/3}$。若取另一个未变槽的输出，在 $v$ 上只需施加那份酉。新的剩余物理因子按[酉传播 (5)](../comparison/gate.md#沿酉演化传播)满足
$\|\Lambda\xi\|\le C(E+p^4)$。与原辅助组成联合态，两者共同纯化这份未变槽。因此按次可加性，在变化分支上**每个**所需单槽的熵至多
$$
                         B=C(E^{2/3}+(1+p)^{8/3}).                 \tag{3}
$$
异槽的操作两两对易，只看一个边缘时可以忽略其它未变槽。未取补片就已有这条界。

## 直接比较

变化在 $X$ 或 $Y$ 时，把给定槽扩成 $J_N=ZZ'_N$，记
$f_N=I(X:Y\mid J_N)$，
$a_N=I(X:Z'_N\mid Z)$，
$b_N=I(X:Z'_N\mid YZ)$，则
$I(X:Y\mid Z)=f_N+a_N-b_N$。
路径为 $(u+t v)/\sqrt{1+t^2}$。在 $t=0$，$a_N,b_N\le\epsilon$，由 (1) 及数据处理。其余两份极限读数如[给定片补全 (4)](../selection/channel.md#先把给定片补全)选取，对 $0,\pm t$ 及变化分支同时逼近。对 $a_N,b_N$ 按[相干分支 (3)](../selection/channel.md#两份相干支路的一阶式)取非负性及 $v$ 分支值至多 $2B$，有
$$
     |\partial a_N|+|\partial b_N|
       \le C[\epsilon/t+t(B+\log(e/t))]\qquad(0<t\le1/2).
$$
对 $f_N$ 用[补片一次不变 (4)](../selection/lift.md#全片与有限输出的差)，其中 $B_v$ 是未变槽和扩大区域的条件信息，至多为其未变槽熵的两倍。因而 $\limsup_N|\partial f_N|$ 也有同一界。若给定片为空，只需这一项。

变化在 $Z$ 时，直接对 $I(X:YZ),I(X:Z)$ 各自作上界。按同一对易子公式的给定端版本，真空距上界至多 $\epsilon$，其 $v$ 分支至多 $2S_v(X)\le2B$，又得到相同右侧。取
$t=\frac12\sqrt{\epsilon/(B+\log(e/\epsilon))}$ 并乘回 $\|b\|$，由
$E^{1/3}\|b\|\le\|\Lambda b\|$ 即得 (2)。

特别，取[随位置收窄时窗的公式 (6)](../membrane/switch.md#窗的图阶无边界倒数)，含[维数变化时的局部减项](variable.md#一枚校正磁场的图界)。对 $j=1$ 所需的充分大固定 $L$，以 $p_L$ 为全部门的 $C^L$ 窗范数之和，同时取 $L$ 足够大以控制 $p$。对同一固定几何，实际割线中三个局部变化的合计至多
$$
             C\sqrt{\epsilon\log(e/\epsilon)}
                                    (1+p_L)^{L+3} .                 \tag{4}
$$
这里将 $p_L$ 的单独一幂及 $4/3$ 次幂都纳入 $L+3$。这不是对给定槽的激发态精度要求，该项另见[负阶梯度比较](precision.md)。
