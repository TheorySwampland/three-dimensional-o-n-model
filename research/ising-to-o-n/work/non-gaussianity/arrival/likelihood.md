# 给定两端实际历史时额外报告的对数似然

**研究推导，待复核。** 在[创新的附加报告](../positive/probe.md)中，对数似然只付任意小的固定幂。这里不需要把报告模拟为逐点独立振幅报告，也不要求平滑窗比到过去的间隙多缩一个幂。

## 结论

取[共同二次变差](bracket.md)的 $A,n$ 和两份嵌套实际历史 $\mathcal Y_u\subset\mathcal Y_v$，分别满足该页的正关联条件。假定 $p\ge2$ 固定任意，
$$
      \max_j\|E_v A_j-E_u A_j\|_p\le C_p n^{-\gamma/2}.
$$
这里 $E_s$ 为给定 $\mathcal Y_s$ 的条件均值，$0<\gamma\le1$。在[未来窗口](../reconnect/array.md#平面与结论)的开关试验中，取 $h=1/n$，$\gamma=1-3\eta$，实际时段长至多 $C hR$，可用固定多个长至多 $C' hR$ 的对齐法向块的子段分割。此式由[时钟的高阶估计 (3)](../discovery/tilt/leg.md#一段时钟的高阶估计)及单窗矩给出。

令 $0<a<1/100$，$0<t\le n^{-1+a}$，取 $V=\sqrt t A+G$，其中 $G$ 为独立标准高斯。对每个固定 $r\ge2$ 有
$$
 \boxed{\qquad
     \left\|\log\frac{dP(V\mid\mathcal Y_v)}
                      {dP(V\mid\mathcal Y_u)}(V)\right\|_r
                  \lesssim_r n^{23a}+n^{1-\gamma+a}.
        \qquad}                                                  \tag{1}
$$

## 证明

给定 $\mathcal Y_s$，$s=u,v$，同时考虑与实际报告独立使用新噪声的 $Z_l=l A+W_l$，$0\le l\le t$，令 $m_{s,l}=\mathbb E[A\mid\mathcal Y_s,Z_l]$。由[额外报告的均值 (6)](bracket.md#停时与撤去截断)，取 $b=33a$，及从终点降剂量的 Jensen 不等式，
$$
       \sup_{0\le l\le t}
           \|\,|m_{s,l}-E_s A|^2\,\|_r\lesssim_r n^{1+22a}.
$$
两个端点使用相同报告路径，在各自的边缘上应用这个估计。由[同一份报告的似然比](../positive/simulate.md#预测的代价)，(1) 内的对数同律于
$$
        N_t+\tfrac12[N]_t,\qquad
             [N]_t=\int_0^t|m_{v,l}-m_{u,l}|^2\,dl ,
$$
其中 $N$ 为给定 $\mathcal Y_v$ 后的连续鞅，从零起步。于是在差中插入 $E_v A,E_u A$，按 $|J|\le C n^2$ 个坐标相加得到
$$
                 \|[N]_t\|_r\lesssim_r t(n^{1+22a}+n^{2-\gamma}).
$$
用鞅平方函数不等式即得 (1)。
